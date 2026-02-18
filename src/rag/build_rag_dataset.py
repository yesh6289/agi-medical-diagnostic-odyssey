import pandas as pd
import chromadb
from sentence_transformers import SentenceTransformer
from tqdm import tqdm
import os

# Paths
DATA_PATH = "D:/Main_Project/Version0/data/synthea"
VECTOR_DB_PATH = "D:/Main_Project/Version0/data/vectorstore"

# Load embedding model
embedder = SentenceTransformer("all-MiniLM-L6-v2")

# Initialize ChromaDB
client = chromadb.PersistentClient(path=VECTOR_DB_PATH)
collection = client.get_or_create_collection("medical_rag")


def load_data():
    files = ["patients.csv", "conditions.csv", "observations.csv", "encounters.csv"]

    for file in files:
        path = os.path.join(DATA_PATH, file)
        if not os.path.exists(path):
            raise FileNotFoundError(f"Missing file: {path}")

    patients = pd.read_csv(os.path.join(DATA_PATH, "patients.csv"))
    conditions = pd.read_csv(os.path.join(DATA_PATH, "conditions.csv"))
    observations = pd.read_csv(os.path.join(DATA_PATH, "observations.csv"))
    encounters = pd.read_csv(os.path.join(DATA_PATH, "encounters.csv"))

    return patients, conditions, observations, encounters



def build_documents(patients, conditions, observations, encounters):
    docs = []

    # Merge conditions with patients
    merged = conditions.merge(
        patients,
        left_on="PATIENT",
        right_on="Id",
        how="left"
    )

    for _, row in merged.iterrows():
        doc = f"""
        Patient Age: {row.get('BIRTHDATE')}
        Condition: {row.get('DESCRIPTION')}
        Clinical Code: {row.get('CODE')}
        """
        docs.append(doc.strip())

    return docs


def store_embeddings(docs):
    print("Embedding and storing documents...")

    for i, doc in enumerate(tqdm(docs)):
        embedding = embedder.encode(doc).tolist()

        collection.add(
            documents=[doc],
            embeddings=[embedding],
            ids=[f"doc_{i}"]
        )


def main():
    patients, conditions, observations, encounters = load_data()
    docs = build_documents(patients, conditions, observations, encounters)
    store_embeddings(docs)
    print("RAG dataset built successfully.")


if __name__ == "__main__":
    main()
