from pydantic import BaseModel
class NoteCreate(BaseModel): title: str; content: str
class NoteResponse(BaseModel): id: str; title: str; content: str; created_at: str
class SearchResult(BaseModel): id: str; title: str; content: str; score: float; created_at: str
