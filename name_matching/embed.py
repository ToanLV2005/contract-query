from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct, SparseVector
from fastembed import SparseTextEmbedding
import json

# Load e5 embedder 
EMBEDDER_NAME = "intfloat/multilingual-e5-large"
model = SentenceTransformer(EMBEDDER_NAME)
sparse_model = SparseTextEmbedding(model_name="Qdrant/bm25")

# Load qdrant
COLLECTION_NAME = "name_storage"
QDRANT_URL = "http://localhost:6333"
client = QdrantClient(QDRANT_URL)


def dense_embed(name):
    return model.encode(
            f"passage: {name}",
            normalize_embeddings=False
        ).tolist()

def sparse_embed(name):
    sparse_result = list(sparse_model.embed([name]))[0]
    sparse_vec = SparseVector(
                indices=sparse_result.indices.tolist(),
                values=sparse_result.values.tolist()
            )
    return sparse_vec

def hybrid_embed_names(names:list):
    """
    Embed name into dense and sparse vector
    Insert into qdrant
    """

    points = []

    for idx, name in enumerate(names):
        dense_vec = dense_embed(name)

        sparse_vec = sparse_embed(name)
        
        points.append(
            PointStruct(
            id=idx,
            vector={
                "dense": dense_vec,
                "sparse": sparse_vec
            },
            payload={
                "name":name
            }
            )
        )

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )


    

    