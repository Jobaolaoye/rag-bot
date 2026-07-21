import faiss
import pickle
import numpy as np

print("Loading FAISS index...")
index = faiss.read_index("customer_support.index")

print("Loading documents...")
with open("documents.pkl", "rb") as f:
    documents = pickle.load(f)

print("Loading embeddings...")
embeddings = np.load("embeddings.npy")

print("✅ Everything loaded successfully!")

print(f"Number of documents: {len(documents)}")
print(f"Embedding shape: {embeddings.shape}")
print(f"FAISS vectors: {index.ntotal}")