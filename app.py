from fastapi import FastAPI
from pydantic import BaseModel
from langchain_groq import ChatGroq
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()
app = FastAPI()

embedder = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vectordb = Chroma(persist_directory="vectordb", embedding_function=embedder)
retriever = vectordb.as_retriever(search_type="similarity", search_kwargs={"k": 4})
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.0)
prompt = PromptTemplate.from_template(
    "Use the following context to answer the question. "
    "If the answer is not in the context, say 'I don't know.'\n\n"
    "Context:\n{context}\n\nQuestion: {question}"
)

qa = RetrievalQA.from_chain_type(
    llm=llm, chain_type="stuff", retriever=retriever,
    return_source_documents=True, chain_type_kwargs={"prompt": prompt}
)

class QueryIn(BaseModel):
    question: str

@app.post("/ask")
def ask(q: QueryIn):
    result = qa({"query": q.question})
    return {"answer": result["result"], "sources": [doc.metadata for doc in result.get("source_documents", [])]}