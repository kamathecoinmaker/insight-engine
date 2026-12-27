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

## API reference

The backend exposes the following routes. The default FastAPI application runs on port `8000`.

| Method | Endpoint | Description |
| --- | --- | --- |
| `GET` | `/` | API health/welcome response |
| `POST` | `/notes/` | Create a note and store its embedding |
| `GET` | `/notes/` | List stored notes |
| `GET` | `/notes/search?q={query}` | Search notes by semantic similarity |
| `DELETE` | `/notes/{note_id}` | Delete a note by ID |

### Create a note

```http
POST /notes/
Content-Type: application/json
```

Request body:

```json
{
  "title": "Project planning",
  "content": "A note containing information to retrieve later."
}
```

The endpoint returns the created note with its ID and creation timestamp.

### List notes

```http
GET /notes/
```

Returns the notes currently stored in the ChromaDB collection.

### Semantic search

```http
GET /notes/search?q=project%20planning
```

Returns up to five semantically similar notes, including a ChromaDB cosine-distance value in the `score` field. An empty query returns HTTP 400.

### Delete a note

```http
DELETE /notes/{note_id}
```

Returns HTTP 204 when the request completes. A missing ID returns HTTP 404.

Interactive API documentation is available at `/docs` when the backend is running.

## Run locally

### Prerequisites

- Python 3.11 recommended (the backend Dockerfile uses Python 3.11)
- Node.js 18 or a compatible version (the frontend Dockerfile uses Node 18)
- npm

### 1. Start the backend

From the repository root:

```bash
cd backend
python -m venv .venv
```

Activate the environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Install dependencies and start the API:

```bash
pip install -r requirements.txt
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API is available at [http://localhost:8000](http://localhost:8000), with interactive documentation at [http://localhost:8000/docs](http://localhost:8000/docs).

The ChromaDB persistent store is created in `backend/chroma_db` when the service runs from the backend directory.

### 2. Start the frontend

Open another terminal:

```bash
cd frontend
npm install
npm start
```

The React development server normally starts at [http://localhost:3000](http://localhost:3000).

**Frontend API configuration:** The current React app uses the relative API base `/notes`. For local development, configure a development proxy from the React server to `http://localhost:8000`, or change the API base in `frontend/src/App.js` to point to the backend. The repository currently does not include a proxy configuration.

## Docker

Build the backend image:

```bash
cd backend
docker build -t insight-engine-backend .
docker run --name insight-engine-api -p 8000:8000 insight-engine-backend
```

Build the frontend image:

```bash
cd frontend
docker build -t insight-engine-frontend .
docker run --name insight-engine-web -p 3000:80 insight-engine-frontend
```

The frontend container serves the production build with Nginx on port 80. The frontend must be configured to reach the backend API in the deployed environment. The current repository does not include a Docker Compose file or a configured production API proxy, so container networking and API routing need to be set up for a complete deployment.

## Configuration and data

- The ChromaDB persistence directory defaults to `./chroma_db`, relative to the backend process's working directory.
- The embedding model defaults to `all-MiniLM-L6-v2`; Sentence Transformers may download model files the first time it is loaded.
- The FastAPI app currently enables CORS for all origins. Restrict this to the actual frontend origin before deployment.
- The current frontend expects the API at the same origin under `/notes`; configure a proxy or update the API base URL when deploying frontend and backend separately.

## Current scope and improvement opportunities

This repository is an early-stage prototype. The checked-in implementation currently provides note listing, semantic search, note creation and deletion at the API layer, and a 3D frontend for browsing and searching notes. The current frontend does not yet expose a note-creation or note-deletion interface.

Before production use, consider:

- Adding frontend workflows for creating and deleting notes.
- Adding loading, empty, and error states for failed API requests.
- Configuring a reliable frontend-to-backend API base URL and production reverse proxy.
- Restricting CORS to trusted origins.
- Adding authentication, user-level data separation, and authorization.
- Validating and limiting note size and search input.
- Handling ChromaDB empty-collection searches and persistence backups.
- Improving keyboard accessibility and providing a non-3D alternative for browsing results.
- Adding automated tests, structured logging, and deployment orchestration.

## Contributing

1. Fork the repository.
2. Create a feature branch.
3. Make a focused change and add tests where appropriate.
4. Run the backend and frontend locally to verify the change.
5. Open a pull request with a clear description and testing notes.

## License

No license is currently specified in this repository. Unless the project owner adds one, permission to reuse, modify, or redistribute the code should not be assumed.

## Links

- **Repository:** https://github.com/kamathecoinmaker/insight-engine
- **Portfolio:** https://kamathecoinmaker.github.io/KN/

---

Maintained by [Kamangu Ng'ona](https://github.com/kamathecoinmaker).
