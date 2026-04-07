from pydantic import BaseModel
from typing import Optional

class Livro(BaseModel):
    titulo: str
    autor: str
    paginas: int
    ano_publicacao: int

class LivroUpdate(BaseModel):
    titulo: Optional[str] = None
    autor: Optional[str] = None
    paginas: Optional[int] = None
    ano_publicacao: Optional[int] = None
