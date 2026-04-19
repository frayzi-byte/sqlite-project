# FastAPI + SQLite (Products API)

API simples de produtos com FastAPI, SQLAlchemy e SQLite.

## Estrutura do projeto

- `app/main.py`: ponto de entrada da aplicação
- `app/core/`: conexão com banco e sessão do SQLAlchemy
- `app/models/`: modelos de banco (tabelas)
- `app/schemas/`: contratos da API (entrada/saída)
- `app/crud/`: consultas e operações diretas no banco
- `app/services/`: regras de negócio e validações
- `app/routers/`: rotas HTTP
- `data/`: arquivo SQLite (`app.db`)

## Fluxo de requisição (request flow)

O fluxo agora está assim:

1. `request` chega no endpoint (`router`)
2. `router` valida parâmetros e injeta dependências (`Depends`)
3. `service` aplica regras de negócio (ex.: validação de faixa de preço)
4. `crud` monta a query SQLAlchemy
5. `db` (SQLite) executa a consulta e retorna os dados

Resumo visual:

`request -> router -> service -> crud/db -> response`

## Conceitos-chave

### 1) Dependency Injection com `Depends`

No FastAPI, usamos `Depends(get_db)` para receber automaticamente uma sessão do banco por requisição:

```python
def list_products(db: Session = Depends(get_db)):
    ...
```

Isso evita criar sessão manualmente em cada endpoint.

### 2) Sessão do SQLAlchemy

`get_db()` abre a sessão, entrega para a rota e fecha no final da requisição:

```python
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

### 3) Diferença entre `model` e `schema`

- `model` (DB): representa tabela/colunas no banco (SQLAlchemy)
- `schema` (API): representa payload de entrada/saída (Pydantic)

Exemplo:

- `Product` (model): tem colunas da tabela `products`
- `ProductCreate`, `ProductUpdate`, `ProductResponse` (schemas): contratos da API

## Exercícios obrigatórios implementados

### 1) Filtro por preço

Endpoint:

`GET /products?min_price=100&max_price=500`

Comportamento:

- aplica `price >= min_price`
- aplica `price <= max_price`
- retorna erro `400` se `min_price > max_price`

### 2) Paginação

Endpoint:

`GET /products?page=1&size=10`

Comportamento:

- `page` inicia em `1`
- `size` padrão `10` (máximo `100`)
- usa `offset` e `limit` na query

### 3) Ordenação

Endpoint:

`GET /products?sort=price_desc`

Opções aceitas em `sort`:

- `id_asc` (padrão)
- `id_desc`
- `name_asc`
- `name_desc`
- `price_asc`
- `price_desc`

## Exemplos práticos

```bash
# Listar todos (padrão: page=1, size=10, sort=id_asc)
curl "http://127.0.0.1:8000/products/"

# Filtrar por faixa de preço
curl "http://127.0.0.1:8000/products/?min_price=100&max_price=500"

# Paginação
curl "http://127.0.0.1:8000/products/?page=2&size=5"

# Ordenação por preço decrescente
curl "http://127.0.0.1:8000/products/?sort=price_desc"

# Combinando tudo
curl "http://127.0.0.1:8000/products/?min_price=50&max_price=1000&page=1&size=20&sort=price_desc"
```

## Rodando o projeto

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Documentação interativa:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`
