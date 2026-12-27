import chromadb, uuid
from datetime import datetime
from chromadb.config import Settings
class ChromaService:
    def __init__(self, persist_directory="./chroma_db"):
        self.client = chromadb.PersistentClient(path=persist_directory, settings=Settings(anonymized_telemetry=False))
        self.collection = self.client.get_or_create_collection(name="notes", metadata={"hnsw:space": "cosine"})
    def add_note(self, title, content, embedding):
        note_id = str(uuid.uuid4()); created_at = datetime.now().isoformat()
        self.collection.add(ids=[note_id], embeddings=[embedding], documents=[content], metadatas=[{"title": title, "created_at": created_at}])
        return note_id
    def get_all_notes(self):
        res = self.collection.get(); notes = []
        if res and res['ids']:
            for id_, doc, meta in zip(res['ids'], res['documents'], res['metadatas']):
                notes.append({"id": id_, "title": meta.get("title","Untitled"), "content": doc, "created_at": meta.get("created_at","")})
        return notes
    def search_notes(self, query_embedding, n_results=5):
        res = self.collection.query(query_embeddings=[query_embedding], n_results=n_results, include=["documents","metadatas","distances"])
        notes = []
        if res and res['ids'] and res['ids'][0]:
            for i, id_ in enumerate(res['ids'][0]):
                notes.append({"id": id_, "title": res['metadatas'][0][i].get("title","Untitled"), "content": res['documents'][0][i], "score": res['distances'][0][i], "created_at": res['metadatas'][0][i].get("created_at","")})
        return notes
    def delete_note(self, note_id):
        try: self.collection.delete(ids=[note_id]); return True
        except: return False
