from langchain_openai import ChatOpenAI
from langchain_community.vectorstores import Qdrant
from .rag_store import embeddings, qdrant_client, COLLECTION

def answer_query(query):
	# Load existing Qdrant vector store
	qstore = Qdrant(
		client=qdrant_client,
		collection_name=COLLECTION,
		embeddings=embeddings
	)

	# Retrieve similar chunks
	retriever = qstore.as_retriever(search_kwargs={"k": 5})

	llm = ChatOpenAI(model="gpt-4.1", temperature=0, openai_api_key="YOUR_KEY")

	# LangChain RetrievalQA
	from langchain.chains import RetrievalQA

	qa_chain = RetrievalQA.from_chain_type(
		llm=llm,
		chain_type="stuff",
		retriever=retriever
	)

	return qa_chain.run(query)
