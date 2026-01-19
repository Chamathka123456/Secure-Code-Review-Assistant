from fastapi import FastAPI
from app.reviewer import review_code

app = FastAPI(title="Secure Code Review Assistant")

@app.post("/review")
def review(payload: dict):
    code = payload.get("code", "")
    return review_code(code)
