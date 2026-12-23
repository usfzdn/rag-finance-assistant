from fastapi import FastAPI, HTTPException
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
    if not request.question.strip():
        raise HTTPException(status_code=400, detail="Please send a question.")
    try:
        answer, hits = ask(request.question)
        return {"answer": answer, "passages": [[h["doc"], h["lang"], h["page"]] for h in hits]}
    except ConnectionError:
        raise HTTPException(status_code=503, detail="Model unavailable, please try again later.")
    