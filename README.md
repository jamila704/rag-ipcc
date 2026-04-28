# RAG App — IPCC AR6 (Groq + LangChain)

Application de Retrieval-Augmented Generation pour interroger les rapports climatiques IPCC AR6.

## Stack technique
- **LLM** : Groq API (llama-3.3-70b-versatile)
- **Embeddings** : HuggingFace all-MiniLM-L6-v2
- **Vector DB** : ChromaDB
- **Backend** : FastAPI
- **Frontend** : Streamlit

## Prérequis
- Python 3.10+
- Une clé API Groq gratuite : https://console.groq.com

## Installation

### 1. Cloner le repo
```bash
git clone https://github.com/TON_USERNAME/rag-ipcc.git
cd rag-ipcc
```

### 2. Créer l'environnement virtuel
```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 4. Configurer la clé API
Crée un fichier `.env` :
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxx

### 5. Télécharger les PDFs IPCC
Place ces PDFs dans le dossier `data/` :
- https://www.ipcc.ch/report/ar6/wg1/downloads/report/IPCC_AR6_WGI_SPM.pdf
- https://www.ipcc.ch/report/ar6/syr/downloads/report/IPCC_AR6_SYR_FullVolume.pdf
- https://www.ipcc.ch/report/ar6/syr/downloads/report/IPCC_AR6_SYR_SPM.pdf

## Exécution

### Étape 1 — Ingestion des PDFs (une seule fois)
```bash
python ingest.py
python embeddings.py
```

### Étape 2 — Lancer le backend
```bash
uvicorn app:app --reload --port 8000
```

### Étape 3 — Lancer le frontend
```bash
streamlit run ui_streamlit.py
```

Ouvre http://localhost:8501 dans ton navigateur.

## Structure du projet
rag-ipcc/
├── data/              # PDFs IPCC (non inclus dans le repo)
├── chunks/            # JSONs générés par ingest.py
├── vectordb/          # Base ChromaDB générée
├── ingest.py          # Extraction et découpage des PDFs
├── embeddings.py      # Vectorisation
├── app.py             # API FastAPI
├── ui_streamlit.py    # Interface Streamlit
├── requirements.txt
└── README.md

## Exemple de questions
- *What does IPCC say about greenhouse gas emissions?*
- *What are the projected temperature increases by 2100?*
- *What mitigation strategies does IPCC recommend?*