# Techlog Solutions CRM

CRM web para gestão de clientes da Techlog Solutions, desenvolvido com FastAPI e SQLite.

## Funcionalidades

- Cadastro e autenticação de usuários
- CRUD completo de clientes (nome, e-mail, telefone)
- Interface web com templates Jinja2
- API REST documentada automaticamente pelo FastAPI
- Suporte a Docker

## Tecnologias

- [FastAPI](https://fastapi.tiangolo.com/) — framework web
- [SQLite](https://www.sqlite.org/) — banco de dados local
- [Jinja2](https://jinja.palletsprojects.com/) — templates HTML
- [Uvicorn](https://www.uvicorn.org/) — servidor ASGI

## Pré-requisitos

- Python 3.12+
- pip

## Instalação e execução local

```bash
# Clone o repositório
git clone <url-do-repositorio>
cd techlog

# Crie e ative o ambiente virtual
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/macOS

# Instale as dependências
pip install -r requirements.txt

# Configure as variáveis de ambiente
copy .env.example .env
# Edite o .env e defina um SESSION_TOKEN seguro

# Inicie o servidor
uvicorn app.main:app --reload
```

A aplicação estará disponível em `http://localhost:8000`.

A documentação interativa da API fica em `http://localhost:8000/docs`.

## Variáveis de ambiente

| Variável        | Descrição                              | Padrão        |
|-----------------|----------------------------------------|---------------|
| `SESSION_TOKEN` | Token usado para validar a sessão web  | `token-senha` |

> Troque o valor padrão por um token seguro em qualquer ambiente que não seja desenvolvimento local.

## Executando com Docker

```bash
docker build -t techlog .
docker run -p 8000:8000 -e SESSION_TOKEN=seu-token-seguro techlog
```

## Endpoints da API

| Método   | Rota                      | Descrição                  |
|----------|---------------------------|----------------------------|
| `GET`    | `/api/clientes/`          | Lista todos os clientes    |
| `GET`    | `/api/clientes/{id}`      | Busca um cliente por ID    |
| `POST`   | `/api/clientes/`          | Cria um novo cliente       |
| `PUT`    | `/api/clientes/{id}`      | Atualiza um cliente        |
| `DELETE` | `/api/clientes/{id}`      | Remove um cliente          |
| `GET`    | `/login/`                 | Página de login            |
| `POST`   | `/login/`                 | Autenticar usuário         |
| `GET`    | `/registro/`              | Página de registro         |
| `POST`   | `/registro/`              | Registrar novo usuário     |
| `GET`    | `/logout`                 | Encerrar sessão            |

## Estrutura do projeto

```
techlog/
├── app/
│   ├── banco_de_dados/
│   │   ├── local.py                 # Conexão com SQLite
│   │   ├── cliente_repositorio.py   # Queries de clientes
│   │   └── usuario_repositorio.py   # Queries de usuários
│   ├── modelos/
│   │   ├── cliente.py               # Schema Pydantic de cliente
│   │   └── usuario.py               # Schema Pydantic de usuário
│   ├── rotas/
│   │   ├── cliente.py               # Rotas de clientes (API + frontend)
│   │   ├── login.py                 # Rota de autenticação
│   │   └── registro.py              # Rota de registro
│   ├── autenticacao_middleware.py   # Middleware de sessão
│   ├── dependencias.py              # Injeção de dependências
│   └── main.py                      # Ponto de entrada da aplicação
├── static/                          # CSS e JavaScript
├── templates/                       # Templates HTML (Jinja2)
├── .env.example                     # Referência de variáveis de ambiente
├── Dockerfile
└── requirements.txt
```
