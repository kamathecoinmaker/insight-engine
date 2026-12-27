from fastapi import APIRouter, HTTPException, Depends
from models import NoteCreate, NoteResponse, SearchResult
from services.chroma_service import ChromaService
from services.embedding_service import EmbeddingService
from typing import List

router = APIRouter(prefix="/notes", tags=["notes"])
def get_chroma(): return ChromaService()
def get_embedding(): return EmbeddingService()

@router.post("/", response_model=NoteResponse, status_code=201)
def create(note: NoteCreate, chroma: ChromaService=Depends(get_chroma), embedding: EmbeddingService=Depends(get_embedding)):
    emb = embedding.embed(note.content)
    note_id = chroma.add_note(note.title, note.content, emb)
    # fetch created
    for n in chroma.get_all_notes():
        if n['id'] == note_id: return n
    return {"id": note_id, "title": note.title, "content": note.content, "created_at": ""}

@router.get("/", response_model=List[NoteResponse])
def list_notes(chroma: ChromaService=Depends(get_chroma)):
    return chroma.get_all_notes()

@router.get("/search", response_model=List[SearchResult])
def search(q: str, chroma: ChromaService=Depends(get_chroma), embedding: EmbeddingService=Depends(get_embedding)):
    if not q.strip(): raise HTTPException(400, "Empty query")
    return chroma.search_notes(embedding.embed(q))

@router.delete("/{note_id}", status_code=204)
def delete(note_id: str, chroma: ChromaService=Depends(get_chroma)):
    if not chroma.delete_note(note_id): raise HTTPException(404, "Not found")
