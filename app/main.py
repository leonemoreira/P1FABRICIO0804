from fastapi import FastAPI
from .routes import router

app = FastAPI(title="API de Gerenciamento de Livros", version="1.0.0")

app.include_router(router)

@app.get("/")
def home():
    return {
        "mensagem": "API de Livros - FastAPI + MongoDB + Docker",
        "aluno": "Leone Moreira",
        "matricula": "202021923",
        "universidade": "Universidade de Vassouras"
    }
