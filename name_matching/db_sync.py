import psycopg2
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct, SparseVectorParams
from name_matching.embed import embed_names, hybrid_embed_names

COLLECTION_NAME = "name_storage"
QDRANT_URL = "http://localhost:6333"
client = QdrantClient(QDRANT_URL)


# DB connection
conn = psycopg2.connect(
    dbname="contract_db",
    user="postgres",
    port="5434",
    host="localhost",
    password="levantoan20102005"
)
cur = conn.cursor()

def create_name_collection(collection_name):
    if client.collection_exists(collection_name):
        return
    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config={
            "dense": VectorParams(
                size=1024,
                distance=Distance.COSINE
            )
        },
        sparse_vectors_config={
            "sparse": SparseVectorParams()
        }
    )

def re_embed_db(collection_name):
    if not client.collection_exists(collection_name):
        return
    
    client.delete_collection(collection_name)
    create_name_collection(collection_name)

    # Reset sync state 
    update_sync_state(0)
    conn.commit()
    
    sync_db()
    print("DB reset")


def get_names_to_embed():
    # Get new names to embed 
    cur.execute(
        """
        SELECT id_cuoi_cung_embed
        FROM trang_thai_bang_embedding
        WHERE ten_bang = %s
        """,
        ("ben_tham_gia_dim",)
    )

    last_embed_id = cur.fetchone()[0]

    cur.execute(
        """
        SELECT ten_ben, ma_ben FROM ben_tham_gia_dim
        WHERE ma_ben > %s
        """,
        (last_embed_id,)
    )

    rows = cur.fetchall()
    if not rows:
        return ([], None)
    names_to_embed = [row[0] for row in rows]
    last_id = rows[-1][1]
    
    return (names_to_embed, last_id)

def update_sync_state(last_id:int):
    cur.execute(
        """
        UPDATE trang_thai_bang_embedding
        SET id_cuoi_cung_embed = %s, cap_nhat_luc = NOW()
        WHERE ten_bang = %s
        """,
        (last_id, "ben_tham_gia_dim")
    )
    

def sync_db():
    """
    Sync DB based on tracked table 
    
    Schedule to run for a fixed time interval
    """
    names, last_id = get_names_to_embed()
    if not names:
        print("No new names to sync")
        return 
    
    try:
        hybrid_embed_names(names)
        update_sync_state(last_id)
        conn.commit()
        print("Synced")
    except Exception as e:
        conn.rollback()
        print(f"Sync failed: {e}")
        raise

if __name__ == "__main__":
    create_name_collection(COLLECTION_NAME)
    sync_db()
