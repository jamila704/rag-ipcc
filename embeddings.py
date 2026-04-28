from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
import json, os

def embed_and_store(chunks_dir="chunks", persist_directory="vectordb"):
    embedder = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    texts = []
    metadatas = []
    for fn in os.listdir(chunks_dir):
        if not fn.endswith(".json"):
            continue
        with open(os.path.join(chunks_dir, fn), "r", encoding="utf8") as f:
            items = json.load(f)
        for it in items:
            texts.append(it["page_content"])
            metadatas.append(it.get("metadata", {}))
    print(f"{len(texts)} chunks à vectoriser...")
    vectordb = Chroma.from_texts(texts=texts, embedding=embedder, metadatas=metadatas, persist_directory=persist_directory)
    vectordb.persist()
    print("Base vectorielle sauvegardée !")

if __name__ == "__main__":
    embed_and_store()