# API de produtos com FastAPI, PostgreSQL e Streamlit

Cadastro de produtos com API REST, banco relacional e interface web, tudo em contêineres. Projeto de estudo inspirado no cadastro de um marketplace, sem vínculo com o Mercado Livre.

```mermaid
flowchart LR
    A[Streamlit :8501] -->|HTTP| B[FastAPI :8000]
    B -->|SQLAlchemy| C[(PostgreSQL)]
```

## Como executar

Requer Docker com Compose.

```bash
git clone https://github.com/SamuelF15/Crud_Mercado_Livre.git
cd Crud_Mercado_Livre
docker compose up --build
```

- Interface: http://localhost:8501
- Documentação da API: http://localhost:8000/docs

## Rotas

| Método | Rota | Ação |
|---|---|---|
| GET | `/products` | Lista os produtos |
| GET | `/products/{id}` | Busca um produto |
| POST | `/products` | Cadastra um produto |
| PUT | `/products/{id}` | Atualiza só os campos enviados |
| DELETE | `/products/{id}` | Remove um produto |

O Pydantic valida os dados na entrada: preço positivo e e-mail válido. Um produto inexistente retorna 404.

## Testes

Os testes usam SQLite, então não precisam do Docker:

```bash
pip install -r src/backend/requirements.txt httpx
python -m unittest discover tests
```

## Estrutura

```
src/
├── backend/    # router (rotas), crud (banco), schema (validação), models (tabelas)
└── frontend/   # interface em Streamlit
tests/          # testes da API
```

As credenciais do `docker-compose.yml` servem apenas para desenvolvimento local.

## Autor

[Samuel Figueiredo](https://github.com/SamuelF15)
