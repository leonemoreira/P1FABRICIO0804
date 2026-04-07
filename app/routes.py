from fastapi import APIRouter, HTTPException
from bson import ObjectId
from .database import livros_collection
from .schemas import Livro, LivroUpdate

router = APIRouter()

@router.get("/livros")
def listar_livros():
    livros = []
    for livro in livros_collection.find():
        livro["_id"] = str(livro["_id"])
        livros.append(livro)
    return livros

@router.post("/livros")
def criar_livro(livro: Livro):
    livro_dict = livro.model_dump()
    resultado = livros_collection.insert_one(livro_dict)
    return {
        "mensagem": "Livro cadastrado com sucesso",
        "id": str(resultado.inserted_id)
    }

@router.get("/livros/{livro_id}")
def buscar_livro(livro_id: str):
    try:
        livro = livros_collection.find_one({"_id": ObjectId(livro_id)})
    except Exception:
        raise HTTPException(status_code=400, detail="ID invalido")
    if livro:
        livro["_id"] = str(livro["_id"])
        return livro
    raise HTTPException(status_code=404, detail="Livro nao encontrado")

@router.put("/livros/{livro_id}")
def atualizar_livro(livro_id: str, livro: LivroUpdate):
    campos = {k: v for k, v in livro.model_dump().items() if v is not None}
    if not campos:
        raise HTTPException(status_code=400, detail="Nenhum campo para atualizar")
    try:
        resultado = livros_collection.update_one(
            {"_id": ObjectId(livro_id)},
            {"$set": campos}
        )
    except Exception:
        raise HTTPException(status_code=400, detail="ID invalido")
    if resultado.matched_count == 0:
        raise HTTPException(status_code=404, detail="Livro nao encontrado")
    return {"mensagem": "Livro atualizado com sucesso"}

@router.delete("/livros/{livro_id}")
def deletar_livro(livro_id: str):
    try:
        resultado = livros_collection.delete_one({"_id": ObjectId(livro_id)})
    except Exception:
        raise HTTPException(status_code=400, detail="ID invalido")
    if resultado.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Livro nao encontrado")
    return {"mensagem": "Livro removido com sucesso"}
