import streamlit as st
import requests

st.title("RAG Demo — IPCC AR6 (Groq + LangChain)")
question = st.text_input("Pose une question sur les rapports IPCC")

if st.button("Demander") and question:
    with st.spinner("Recherche en cours..."):
        resp = requests.post("http://localhost:8000/ask", json={"question": question})
    if resp.ok:
        data = resp.json()
        st.subheader("Réponse")
        st.write(data["answer"])
        st.subheader("Sources")
        for src in data["sources"]:
            st.json(src)
    else:
        st.error("Erreur API : " + str(resp.status_code))