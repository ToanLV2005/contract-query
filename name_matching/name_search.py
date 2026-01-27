from sentence_transformers import SentenceTransformer
from typing import List, Dict, Any
from name_matching.embed import dense_embed, sparse_embed
from qdrant_client import QdrantClient
from qdrant_client.models import Prefetch, FusionQuery, Fusion, SparseVector
import requests

COLLECTION_NAME = "name_storage"
QDRANT_URL = "http://localhost:6333"
EMBEDDER_NAME = "intfloat/multilingual-e5-large"
client = QdrantClient(QDRANT_URL)
model = SentenceTransformer(EMBEDDER_NAME)


def hybrid_search_vector(
        dense_vec,
        sparse_vec
):
    
    """
    Hybrid retrieval for company name

    dense: capturing semantic meaning in the name
    sparse: keyword exact match
    """
    results = client.query_points(
        collection_name=COLLECTION_NAME,
        prefetch=[
            Prefetch(query=dense_vec, using="dense",limit=20),
            Prefetch(query=sparse_vec, using="sparse", limit=20)
        ],
        query=FusionQuery(fusion=Fusion.RRF),
        limit=10,
        with_payload=True
    )
    return results.points
    

def get_name_in_db(name:str):
    """
    Search for similar name exist in the DB
    """

    dense_vec = dense_embed(name)
    sparse_vec = sparse_embed(name)

    hits = hybrid_search_vector(dense_vec, sparse_vec)

    name_list =  [(hit.payload['name'], hit.score) for hit in hits]
    
    return name_list
