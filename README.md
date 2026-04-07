# Projeto CRUD Biblioteca — FastAPI + MongoDB + Docker

**Aluno:** Leone Moreira  
**Matrícula:** 202021923  
**Curso:** Engenharia de Software  
**Universidade:** Universidade de Vassouras  

---

## Descrição do Projeto

Este projeto consiste em uma API REST modularizada para o gerenciamento de uma **Biblioteca** (Livros). A aplicação foi desenvolvida utilizando **FastAPI** para o backend e **MongoDB** como banco de dados NoSQL. Todo o ambiente é orquestrado via **Docker**, garantindo que tanto a API quanto o banco de dados rodem de forma isolada e consistente.

### Atributos do Schema (Livro):
1.  **titulo**: String (Título do livro)
2.  **autor**: String (Autor da obra)
3.  **paginas**: Integer (Quantidade de páginas)
4.  **ano_publicacao**: Integer (Ano de lançamento)

---

## Arquitetura Modular

Seguindo os padrões apresentados em aula, o código está organizado da seguinte forma:

```
projeto_livros/
├── app/
│   ├── __init__.py
│   ├── main.py        # Ponto de entrada da aplicação
│   ├── database.py    # Configuração da conexão com MongoDB
│   ├── schemas.py     # Modelos de dados (Pydantic)
│   └── routes.py      # Definição dos endpoints (Rotas)
├── Dockerfile         # Configuração da imagem da API
├── docker-compose.yaml # Orquestração da API + MongoDB
├── requirements.txt   # Dependências do Python
└── README.md          # Documentação do projeto
```

---

## Como Executar a Aplicação

### 1. Pré-requisitos
*   Docker Desktop instalado e rodando.
*   Git (para clonar o repositório).

### 2. Subir o ambiente completo
Dentro da pasta do projeto, execute:
```bash
docker compose up --build
```
Este comando irá:
1.  Baixar a imagem do MongoDB.
2.  Construir a imagem da nossa API (Dockerfile).
3.  Iniciar ambos os serviços.

### 3. Acessar a Documentação
Após o comando acima terminar, a API estará disponível em:
*   **Swagger UI (Interativo):** [http://localhost:8000/docs](http://localhost:8000/docs)
*   **Redoc:** [http://localhost:8000/redoc](http://localhost:8000/redoc)

---


