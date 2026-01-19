from sentence_transformers import SentenceTransformer
import chromadb

embedder = SentenceTransformer("all-MiniLM-L6-v2")
client = chromadb.Client()
collection = client.get_or_create_collection("medical_knowledge")

def add_documents(docs):
    embeddings = embedder.encode(docs).tolist()
    ids = [f"doc_{i}" for i in range(len(docs))]
    collection.add(documents=docs, embeddings=embeddings, ids=ids)

def query_knowledge(query, k=3):
    q_emb = embedder.encode(query).tolist()
    return collection.query(query_embeddings=[q_emb], n_results=k)
