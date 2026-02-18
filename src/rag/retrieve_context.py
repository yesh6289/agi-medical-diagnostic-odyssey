import chromadb
from sentence_transformers import SentenceTransformer

VECTOR_DB_PATH = "D:/Main_Project/Version0/data/vectorstore"

# Load embedding model once
embedder = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to vector DB
client = chromadb.PersistentClient(path=VECTOR_DB_PATH)
collection = client.get_collection("medical_rag")


def retrieve_context(query, k=3):
    """
    Retrieve relevant clinical context from vector DB.
    """

    emb = embedder.encode(query).tolist()

    results = collection.query(
        query_embeddings=[emb],
        n_results=k
    )

    docs = results.get("documents", [[]])[0]

    return "\n".join(docs) if docs else "No relevant context found."
