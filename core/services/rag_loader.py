from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from django.conf import settings

def load_and_chunk(file_path):
	# Choose loader based on file type
	if file_path.endswith(".pdf"):
		loader = PyPDFLoader(file_path)
	elif file_path.endswith(".docx"):
		loader = Docx2txtLoader(file_path)
	else:
		loader = TextLoader(file_path, encoding="utf-8")

	documents = loader.load()

	# Chunk documents
	splitter = RecursiveCharacterTextSplitter(
		chunk_size=600,
		chunk_overlap=200
	)

	chunks = splitter.split_documents(documents)
	return chunks

# docker run -p 6333:6333 -p 6334:6334 \
#     -v "$(pwd)/qdrant_storage:/qdrant/storage:z" \
#     qdrant/qdrant