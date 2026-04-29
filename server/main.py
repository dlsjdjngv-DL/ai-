from fastapi import FastAPI
from pydantic import BaseModel
from reviewer import review_code

app = FastAPI()

class CodeRequest(BaseModel):
    diff: str

@app.get("/")
def root():
    return {"msg": "AI Code Review Agent Running"}

@app.post("/review")
def review(req: CodeRequest):
    result = review_code(req.diff)
    return {"review": result}