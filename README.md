# Insight Engine

**Insight Engine** is an experimental full-stack semantic search and knowledge-retrieval application. It stores text notes, converts their content into dense vector embeddings, and uses ChromaDB to retrieve semantically related notes from natural-language queries. A React interface visualises notes as an interactive 3D constellation, with search matches highlighted around the centre of the scene.

## Project category

**AI / Machine Learning · Semantic Search · Full-Stack Web Application**

This project is best categorised as an AI-powered semantic information retrieval prototype. It combines a Python API and vector database with a React and Three.js visual interface. It is not a general-purpose analytics dashboard or a trained foundation model.

## Core capabilities

- **Text-note storage:** Create, list, and delete notes through the REST API.
- **Semantic embeddings:** Encode note content and search queries using the `all-MiniLM-L6-v2` Sentence Transformers model.
- **Vector similarity retrieval:** Store embeddings in a persistent ChromaDB collection and retrieve the closest matches.
- **3D knowledge visualisation:** Render notes as interactive Three.js spheres in a React scene.
- **Search highlighting:** Pull matching notes towards the centre of the visualisation and highlight them.
- **Note inspection:** Select a sphere to view its title and content.
- **Container support:** Backend and frontend Dockerfiles are included.

## Technology stack

| Layer | Technology | Role |
| --- | --- | --- |
| Frontend | React 18 | User interface and application state |
| 3D visualisation | Three.js | 3D scene, vectors, and object positioning |
| React 3D | React Three Fiber, Drei | Declarative Three.js rendering and orbit controls |
| Backend | Python, FastAPI | REST API and request validation |
| Embeddings | Sentence Transformers | Text-to-vector encoding |
| Embedding model | `all-MiniLM-L6-v2` | Semantic representation of text |
| Vector database | ChromaDB | Persistent vector storage and nearest-neighbour retrieval |
| Data models | Pydantic | Request and response schemas |
| Containers | Docker | Backend and frontend container images |

## Architecture

The application has two main parts:

1. **FastAPI backend** — exposes note endpoints, creates text embeddings, and delegates vector persistence and similarity queries to ChromaDB.
2. **React frontend** — loads the notes, submits semantic searches, and displays the notes in an interactive 3D scene.

```text
insight-engine/
├── backend/
│   ├── main.py                 # FastAPI application and CORS setup
│   ├── models.py               # Pydantic data models
│   ├── requirements.txt        # Python dependencies
│   ├── routers/
│   │   └── notes.py            # Note and search endpoints
│   ├── services/
│   │   ├── chroma_service.py   # ChromaDB persistence and retrieval
│   │   └── embedding_service.py# Sentence Transformer embeddings
│   └── Dockerfile
└── frontend/
    ├── public/
    │   └── index.html
    ├── src/
    │   ├── App.js              # React app and 3D scene
    │   ├── App.css             # Interface styling
    │   └── index.js
    ├── package.json
    └── Dockerfile
```

## How semantic search works

1. Note text is passed to the backend.
2. The embedding service encodes the note content using `all-MiniLM-L6-v2`.
3. ChromaDB stores the text, its metadata, and its embedding in the persistent `notes` collection.
4. When a user searches, the query is encoded using the same embedding model.
5. ChromaDB compares the query vector with stored note vectors using cosine distance and returns up to five nearest results.
6. The frontend highlights matching notes and animates them towards the centre of the 3D scene.

**Interpreting results:** ChromaDB's returned `score` in this implementation is the distance value. With cosine distance, smaller values indicate closer vectors; it should not be interpreted as a percentage or a higher-is-better relevance score.

