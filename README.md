# AI-Powered Employee Management System

An AI-powered Employee Management System that recommends suitable employees based on their skills and availability using Retrieval-Augmented Generation (RAG).

## Features

- Employee and department management
- Project and skill management
- Employee workload and availability tracking
- AI-powered employee recommendations
- Semantic search using ChromaDB
- JWT authentication
- Role-based access control (RBAC)
- Interactive admin dashboard
- REST API documentation with Swagger UI

## Technologies Used

| Category | Technologies |
|---|---|
| Backend | Python, FastAPI |
| Database | MySQL, SQLAlchemy, Alembic |
| Artificial Intelligence | LangChain, RAG, Ollama |
| Language Model | Qwen3:1.7b |
| Embeddings | Nomic Embed Text |
| Vector Database | ChromaDB |
| Frontend | HTML, CSS, JavaScript |
| Security | JWT, RBAC, Password Hashing |
| Testing | Python unittest |

## RAG Workflow

1. Retrieve employee profiles from MySQL.
2. Convert employee information into documents.
3. Generate vector embeddings using Nomic Embed Text.
4. Store employee documents and embeddings in ChromaDB.
5. Retrieve relevant profiles through a LangChain agent.
6. Verify employee skills and availability.
7. Return matching employees with available capacity and source references.

## Installation and Setup

### 1. Create a virtual environment

```powershell
python -m venv env
.\env\Scripts\Activate.ps1
pip install -r backend\requirements.txt
```

### 2. Configure environment variables

Create a `.env` file inside the backend folder using `.env.example` as a template.

### 3. Configure the database

Create a MySQL database named `employee_management`.

```powershell
cd backend
alembic upgrade head
```

Register an account and assign the Admin role in MySQL:

```sql
UPDATE `user` AS u
JOIN `role` AS r ON r.role_name = 'Admin'
SET u.role_id = r.role_id
WHERE u.email = 'your-email@example.com';
```

### 4. Configure Ollama

Install and start Ollama, then download the required models:

```powershell
ollama pull qwen3:1.7b
ollama pull nomic-embed-text
```

### 5. Index employee profiles

After adding employee records to the database, run:

```powershell
python -m core.rag_ingest
```

### 6. Run the application

```powershell
uvicorn main:app --reload
```

## Application URLs

- Admin Dashboard: http://127.0.0.1:8000/app
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Testing

From the backend directory:

```powershell
python -m unittest discover -s tests -v
```

Five unit tests cover request validation and employee workload calculation.

## Limitations

- Employee profiles require re-indexing when relevant employee information changes.
- Semantic retrieval is limited to a subset of employee profiles.
- Recommendation quality depends on employee data and model performance.

## Future Improvements

- Automatic vector database synchronization
- Advanced employee ranking
- Improved recommendation evaluation
- Expanded automated testing
