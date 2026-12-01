# CS348 Music Library

A music library web app built with FastAPI and PostgreSQL.

## Setup

**1. Install dependencies**
```bash
pip install fastapi uvicorn psycopg2-binary python-multipart
```

**2. Create the database**
```bash
psql -U postgres -c "CREATE DATABASE cs348_music;"
psql -U postgres -d cs348_music -f schema.sql
```

**3. Update DB credentials in `main.py`**
```python
DB_CONFIG = dict(host="localhost", port=5432, dbname="cs348_music", user="postgres", password="yourpassword")
```

**4. Run**
```bash
uvicorn main:app --reload
```
Open http://localhost:8000

## AI Usage
- **Tool used:** Claude (Anthropic)
- **Tasks assisted:** Schema design, FastAPI route boilerplate, HTML/CSS UI
- **Verification:** All queries tested manually against a local PostgreSQL instance. Parameterised queries confirmed safe against SQL injection. Indexes chosen based on most frequent queries.
