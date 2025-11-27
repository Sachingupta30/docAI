# rag_store.py

from langchain_community.vectorstores import Qdrant
from langchain_huggingface import HuggingFaceEmbeddings
from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance


# -----------------------------
# Embeddings Model
# -----------------------------
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

VECTOR_SIZE = 384   # MiniLM-L6 embedding dimension
COLLECTION = "rag_test_docs"


# -----------------------------
# Connect to Qdrant
# -----------------------------
qdrant_client = QdrantClient(
    url="http://localhost:6333",
)


# -----------------------------
# Create collection if needed
# -----------------------------
def init_collection():
	collections = qdrant_client.get_collections().collections
	exists = any(c.name == COLLECTION for c in collections)

	if not exists:
		qdrant_client.recreate_collection(
			collection_name=COLLECTION,
			vectors_config=VectorParams(
				size=VECTOR_SIZE,
				distance=Distance.COSINE
			)
		)


# -----------------------------
# Store document chunks
# -----------------------------
def store_chunks(chunks):
	"""Store pre-chunked documents into Qdrant."""

	# Ensure collection exists
	init_collection()

	# Create vector store wrapper
	vector_store = Qdrant(
		client=qdrant_client,
		collection_name=COLLECTION,
		embeddings=embeddings,
	)

	# Add documents
	ids = vector_store.add_documents(chunks)

	print(f"Stored {len(chunks)} chunks in collection '{COLLECTION}'.")

	return ids

def test_points():
	scroll = qdrant_client.scroll(
		collection_name="rag_test_docs",
		limit=5,
		with_payload=True
	)

	print(scroll)