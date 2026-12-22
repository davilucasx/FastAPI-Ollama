# FastAPI - CRUD de Produtos com LLM

Projeto desenvolvido para praticar os conceitos fundamentais do **FastAPI**, integração com **PostgreSQL** e utilização de modelos de linguagem (LLM) através do **Ollama**.

## Tecnologias utilizadas

- Python
- FastAPI
- PostgreSQL
- Psycopg
- Pydantic
- HTTPX
- Ollama
- Qwen 2.5 3B

## Funcionalidades

### CRUD de produtos

A aplicação permite:

- Cadastrar produtos.
- Listar produtos.
- Buscar um produto pelo ID.
- Atualizar produtos.
- Excluir produtos.

### Integração com LLM

A aplicação possui uma rota de comunicação com o Ollama.

A inteligência artificial recebe informações dos produtos cadastrados no PostgreSQL e utiliza esses dados como contexto para responder às perguntas do usuário.

**Exemplos de perguntas:**

- Quais produtos estão cadastrados?
- Qual é o preço dos produtos?
- Quais produtos possuem estoque disponível?

## Estrutura do projeto

```text
FastApi/
│
├── main.py
├── schemas.py
├── database.py
├── repository.py
├── storage.py
│
├── routers/
│   ├── products.py
│   └── llm.py
│
├── .env
├── .env.example
├── .gitignore
└── README.md
```

## Requisitos

- Python 3.10 ou superior.
- PostgreSQL instalado e em execução.
- Ollama instalado.
- Modelo `qwen2.5:3b` disponível no Ollama.

## Instalação

Clone o repositório:

```bash
git clone URL_DO_REPOSITORIO
cd FastApi
```

Crie um ambiente virtual:

```bash
python -m venv venv
```

Ative o ambiente virtual no Windows:

```cmd
venv\Scripts\activate
```

Instale as dependências:

```bash
pip install "fastapi[standard]" httpx "psycopg[binary]" python-dotenv
```

## Configuração do ambiente

Crie um arquivo `.env` na raiz do projeto, utilizando o `.env.example` como referência.

Configure a conexão com o PostgreSQL e as informações do Ollama.

## Banco de dados

Crie um banco de dados PostgreSQL chamado `fastapi_db`.

A aplicação utiliza a tabela `products`, com os seguintes campos:

| Campo | Tipo |
|---|---|
| id | SERIAL |
| name | VARCHAR(50) |
| description | TEXT |
| price | FLOAT |
| stock | INTEGER |

## Ollama

Baixe o modelo utilizado pelo projeto:

```bash
ollama pull qwen2.5:3b
```

Certifique-se de que o Ollama esteja em execução antes de utilizar a rota da LLM.

## Executando a aplicação

Na raiz do projeto, execute:

```bash
fastapi dev main.py
```

A documentação interativa da API estará disponível em:

```text
http://127.0.0.1:8000/docs
```

## Rotas principais

| Método | Rota | Descrição |
|---|---|---|
| GET | `/products/` | Lista produtos |
| GET | `/products/{product_id}` | Busca produto |
| POST | `/products/` | Cadastra produto |
| PUT | `/products/{product_id}` | Atualiza produto |
| DELETE | `/products/{product_id}` | Exclui produto |
| POST | `/llm/ask` | Envia pergunta para a LLM |

## Objetivo do projeto

Este projeto tem como objetivo explorar a construção de APIs REST com FastAPI, persistência de dados utilizando PostgreSQL e integração com modelos de linguagem locais através do Ollama.
