from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import notes

app = FastAPI(title="Insight-Engine")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
app.include_router(notes.router)

@app.get("/")
def root(): return {"message": "Insight-Engine API"}
