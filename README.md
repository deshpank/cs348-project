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

---

## AI Usage

**Tool used:** Claude (Anthropic)

**Tasks AI assisted with:**

- **Schema design** — Claude suggested the initial 5-table structure (artists, albums, songs, playlists, playlist_songs) and the foreign key relationships between them. I reviewed the design, changed the `formed_year` column to `followers` to better fit my domain, removed the `play_count` column from songs after deciding not to implement that feature, and added the `GUTS (spilled)` album and updated all song data to reflect my actual chosen artists.

- **FastAPI route boilerplate** — Claude generated the initial structure for CRUD routes (GET/POST for create, edit, update, delete). I reviewed every route, corrected bugs such as the `play_count` references that remained after removing the column, fixed the year filter bug where empty fields caused an `int` parse error, and restructured the filter logic on the songs page based on my own feedback.

- **HTML/CSS UI** — Claude generated the dark-themed UI shell and table/form layouts. I gave iterative feedback to remove features I didn't want (PDF download, playlist dropdown on songs page), adjust filter fields, and fix layout issues.

- **SQL queries** — Claude wrote initial versions of the parameterised queries. I verified each query ran correctly against my local PostgreSQL instance, confirmed the `%s` placeholder pattern protects against SQL injection, and manually tested edge cases such as empty filter fields and missing foreign keys.

- **Transactions and isolation levels** — Claude implemented the `set_isolation()` helper and applied isolation levels across write operations. I reviewed the justification for each level and confirmed the REPEATABLE_READ choice for `playlist_add_song` addresses a real race condition.

**How I verified AI-generated output:**

- Ran all queries manually in psql before integrating them
- Tested every CRUD operation and filter in the browser
- Fixed multiple bugs that Claude's output introduced (trailing commas in SQL, wrong column references, integer parse errors on empty form fields)
- Read and understood every function in `main.py` before recording the demo
- Cross-referenced psycopg2 and FastAPI official documentation to confirm correctness of parameterised queries and form handling

**What I did not use AI for:**

- Choosing the domain (music library) and the specific artists, albums, and songs
- Recording and structuring the demo
- Understanding and explaining the code during the demo
