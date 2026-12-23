from fastapi import FastAPI
from pydantic import BaseModel
from ask import ask

app = FastAPI()

class Request(BaseModel):
    question: str



@app.get("/hello")
def hello():
    return {"message": "API working!"}

@app.get("/about")
def about():
    return {"project": "RAG finance assistant", "model": "qwen3:8b"}

@app.post("/ask")
def ask_question(request: Request):
    answer, hits = ask(request.question)

    return {"answer": answer, "passages": [[h["doc"], h["lang"], h["page"]] for h in hits]}