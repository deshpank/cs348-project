"""
CS348 Database Project - Stage 2
Music Library Application
FastAPI + PostgreSQL backend with HTML/CSS frontend
"""

import psycopg2
import psycopg2.extras
from fastapi import FastAPI, Form, HTTPException
from fastapi.responses import HTMLResponse

app = FastAPI()

# Backend - Python (FastAPI) - For setup, raw SQL queries, etc.
# Database - PostgreSQL - For storing and managing data, supports SQL, indexing, and procedures.
# Frontend - HTML, CSS - For user interface, renders server directly from Python.

# Run: uvicorn main:app --reload

DB_CONFIG = dict(
    host="localhost",
    port=5432,
    dbname="cs348_music",
    user="postgres",
    password="admin",
)

def get_conn():
    return psycopg2.connect(**DB_CONFIG)

def set_isolation(conn, level: str):
    """
    Set the isolation level for a psycopg2 connection.
    """
    levels = {
        "READ_COMMITTED":  psycopg2.extensions.ISOLATION_LEVEL_READ_COMMITTED,
        "REPEATABLE_READ": psycopg2.extensions.ISOLATION_LEVEL_REPEATABLE_READ,
        "SERIALIZABLE":    psycopg2.extensions.ISOLATION_LEVEL_SERIALIZABLE,
    }
    conn.set_isolation_level(levels[level])


# ═════════════════════════════════════════════════════════════════════════════
#  HTML SHELL
# ═════════════════════════════════════════════════════════════════════════════
def page(body: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>CS348 Music Library</title>
<style>
  *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
  :root {{
    --bg:       #0e0e12;
    --surface:  #18181f;
    --card:     #1f1f2a;
    --border:   #2e2e3e;
    --accent:   #7c6af7;
    --accent2:  #a78bfa;
    --text:     #e8e8f0;
    --muted:    #8888aa;
    --danger:   #f87171;
    --success:  #4ade80;
    --font:     'Inter', system-ui, sans-serif;
    --radius:   10px;
  }}
  html {{ font-size: 15px; }}
  body {{
    font-family: var(--font);
    background: var(--bg);
    color: var(--text);
    min-height: 100vh;
    display: flex;
    flex-direction: column;
  }}
  nav {{
    background: var(--surface);
    border-bottom: 1px solid var(--border);
    padding: 0 2rem;
    display: flex;
    align-items: center;
    gap: 2rem;
    height: 56px;
    position: sticky;
    top: 0;
    z-index: 100;
  }}
  .nav-logo {{
    font-size: 1.1rem;
    font-weight: 700;
    color: var(--accent2);
    letter-spacing: -.02em;
    text-decoration: none;
    white-space: nowrap;
  }}
  nav a {{
    color: var(--muted);
    text-decoration: none;
    font-size: .9rem;
    padding: 4px 0;
    border-bottom: 2px solid transparent;
    transition: color .15s, border-color .15s;
  }}
  nav a:hover, nav a.active {{ color: var(--text); border-color: var(--accent); }}
  main {{
    max-width: 1100px;
    width: 100%;
    margin: 0 auto;
    padding: 2rem 1.5rem 4rem;
    flex: 1;
  }}
  h1 {{ font-size: 1.6rem; font-weight: 700; margin-bottom: 1.5rem; }}
  h2 {{ font-size: 1.15rem; font-weight: 600; margin-bottom: 1rem; color: var(--accent2); }}
  .card {{
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 1.25rem 1.5rem;
    margin-bottom: 1.5rem;
  }}
  .table-wrap {{ overflow-x: auto; }}
  table {{ width: 100%; border-collapse: collapse; font-size: .88rem; }}
  th {{
    text-align: left;
    padding: 8px 12px;
    color: var(--muted);
    font-weight: 500;
    border-bottom: 1px solid var(--border);
    white-space: nowrap;
  }}
  td {{ padding: 9px 12px; border-bottom: 1px solid var(--border); vertical-align: middle; }}
  tr:last-child td {{ border-bottom: none; }}
  tr:hover td {{ background: rgba(124,106,247,.06); }}
  .form-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
    gap: .75rem;
  }}
  .form-group {{ display: flex; flex-direction: column; gap: .35rem; }}
  label {{ font-size: .8rem; color: var(--muted); font-weight: 500; }}
  input, select, textarea {{
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 6px;
    color: var(--text);
    padding: .45rem .7rem;
    font-size: .88rem;
    font-family: inherit;
    width: 100%;
    transition: border-color .15s;
  }}
  input:focus, select:focus, textarea:focus {{ outline: none; border-color: var(--accent); }}
  select option {{ background: var(--surface); }}
  .btn {{
    display: inline-flex;
    align-items: center;
    gap: .4rem;
    border: none;
    border-radius: 6px;
    padding: .45rem .9rem;
    font-size: .85rem;
    font-weight: 500;
    cursor: pointer;
    font-family: inherit;
    transition: opacity .15s, transform .1s;
    text-decoration: none;
  }}
  .btn:active {{ transform: scale(.97); }}
  .btn-primary {{ background: var(--accent); color: #fff; }}
  .btn-danger  {{ background: var(--danger);  color: #fff; }}
  .btn-ghost   {{ background: transparent; color: var(--muted); border: 1px solid var(--border); }}
  .btn:hover   {{ opacity: .85; }}
  .btn-row     {{ display: flex; gap: .5rem; flex-wrap: wrap; margin-top: 1rem; }}
  .filter-bar  {{ display: flex; gap: .75rem; align-items: flex-end; flex-wrap: wrap; margin-bottom: 1.25rem; }}
  .filter-bar .form-group {{ min-width: 140px; }}
  .badge {{ display: inline-block; padding: 2px 8px; border-radius: 99px; font-size: .75rem; font-weight: 600; }}
  .badge-purple {{ background: rgba(124,106,247,.2); color: var(--accent2); }}
  .badge-green  {{ background: rgba(74,222,128,.15); color: var(--success); }}
  .flash {{ padding: .6rem 1rem; border-radius: 6px; margin-bottom: 1rem; font-size: .88rem; font-weight: 500; }}
  .flash-ok  {{ background: rgba(74,222,128,.12);  color: var(--success); border: 1px solid rgba(74,222,128,.3); }}
  .flash-err {{ background: rgba(248,113,113,.12); color: var(--danger);  border: 1px solid rgba(248,113,113,.3); }}
  .muted {{ color: var(--muted); }}
  .sec-header {{ display: flex; align-items: center; justify-content: space-between; margin-bottom: 1rem; }}
</style>
</head>
<body>
<nav>
  <a class="nav-logo" href="/">♪ MusicDB</a>
  <a href="/">Songs</a>
  <a href="/artists">Artists</a>
  <a href="/albums">Albums</a>
  <a href="/playlists">Playlists</a>
  <a href="/report">Report</a>
</nav>
<main>
{body}
</main>
</body>
</html>"""


# ═════════════════════════════════════════════════════════════════════════════
#  SONGS
# ═════════════════════════════════════════════════════════════════════════════
@app.get("/", response_class=HTMLResponse)
def songs_page(
    msg: str = "", err: str = "",
    genre: str = "",
    country: str = "",
    search: str = "",
    min_year: str = "",
    max_year: str = "",
):
    conn = get_conn()
    cur  = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)

    # Safely convert year strings — blank or non-numeric becomes None
    min_yr = int(min_year) if min_year and min_year.strip().lstrip('-').isdigit() else None
    max_yr = int(max_year) if max_year and max_year.strip().lstrip('-').isdigit() else None

    # Dynamic drop-downs — built from DB (demonstrates requirement 2c)
    cur.execute("SELECT DISTINCT genre FROM artists WHERE genre IS NOT NULL ORDER BY genre")
    genres = [r["genre"] for r in cur.fetchall()]

    cur.execute("SELECT DISTINCT country FROM artists WHERE country IS NOT NULL ORDER BY country")
    countries = [r["country"] for r in cur.fetchall()]

    # Parameterised filter query — safe against SQL injection
    where  = ["1=1"]
    params: list = []

    if genre:
        where.append("ar.genre = %s")
        params.append(genre)
    if country:
        where.append("ar.country = %s")
        params.append(country)
    if search:
        # Universal search: matches song title, album title, or artist name
        where.append("(s.title ILIKE %s OR al.title ILIKE %s OR ar.name ILIKE %s)")
        params.extend([f"%{search}%", f"%{search}%", f"%{search}%"])
    if min_yr:
        where.append("al.release_year >= %s")
        params.append(min_yr)
    if max_yr:
        where.append("al.release_year <= %s")
        params.append(max_yr)

    cur.execute(f"""
        SELECT s.song_id, s.title, ar.name AS artist, al.title AS album,
               al.release_year, s.duration_sec
        FROM songs s
        JOIN artists ar ON ar.artist_id = s.artist_id
        LEFT JOIN albums al ON al.album_id = s.album_id
        WHERE {' AND '.join(where)}
        ORDER BY ar.name, s.title
    """, params)
    songs = cur.fetchall()
    cur.close(); conn.close()

    def fmt(sec):
        if sec is None: return "—"
        return f"{sec//60}:{sec%60:02d}"

    genre_opts = "".join(
        f'<option value="{g}" {"selected" if g==genre else ""}>{g}</option>'
        for g in genres
    )
    country_opts = "".join(
        f'<option value="{c}" {"selected" if c==country else ""}>{c}</option>'
        for c in countries
    )

    rows = "".join(f"""
        <tr>
          <td>{s['song_id']}</td>
          <td>{s['title']}</td>
          <td>{s['artist']}</td>
          <td>{s['album'] or '<span class="muted">—</span>'}</td>
          <td>{s['release_year'] or '<span class="muted">—</span>'}</td>
          <td>{fmt(s['duration_sec'])}</td>
          <td>
            <div style="display:flex;gap:.4rem">
              <a class="btn btn-ghost" href="/songs/edit/{s['song_id']}">Edit</a>
              <form method="post" action="/songs/delete/{s['song_id']}" onsubmit="return confirm('Delete this song?')">
                <button class="btn btn-danger" type="submit">Delete</button>
              </form>
            </div>
          </td>
        </tr>""" for s in songs)

    flash = ""
    if msg: flash = f'<div class="flash flash-ok">{msg}</div>'
    if err: flash = f'<div class="flash flash-err">{err}</div>'

    body = f"""
    <div class="sec-header">
      <h1>Songs</h1>
      <a class="btn btn-primary" href="/songs/new">+ Add Song</a>
    </div>
    {flash}
    <div class="card">
      <h2>Filter</h2>
      <form method="get" action="/">
        <div class="filter-bar">
          <div class="form-group">
            <label>Genre (from DB)</label>
            <select name="genre">
              <option value="">All Genres</option>
              {genre_opts}
            </select>
          </div>
          <div class="form-group">
            <label>Country (from DB)</label>
            <select name="country">
              <option value="">All Countries</option>
              {country_opts}
            </select>
          </div>
          <div class="form-group">
            <label>Search</label>
            <input name="search" value="{search}" placeholder="song, album, or artist…">
          </div>
          <div class="form-group">
            <label>Min release year</label>
            <input name="min_year" type="number" value="{min_year}" placeholder="e.g. 2019">
          </div>
          <div class="form-group">
            <label>Max release year</label>
            <input name="max_year" type="number" value="{max_year}" placeholder="e.g. 2024">
          </div>
        </div>
        <div class="btn-row">
          <button class="btn btn-primary" type="submit">Apply Filters</button>
          <a class="btn btn-ghost" href="/">Clear</a>
        </div>
      </form>
    </div>
    <div class="card">
      <div class="table-wrap">
        <table>
          <thead><tr>
            <th>#</th><th>Title</th><th>Artist</th><th>Album</th><th>Year</th><th>Duration</th><th>Actions</th>
          </tr></thead>
          <tbody>{rows or '<tr><td colspan="7" class="muted" style="text-align:center;padding:2rem">No songs found.</td></tr>'}</tbody>
        </table>
      </div>
    </div>"""
    return page(body)


@app.get("/songs/new", response_class=HTMLResponse)
def songs_new():
    conn = get_conn()
    cur  = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cur.execute("SELECT artist_id, name FROM artists ORDER BY name")
    artists = cur.fetchall()
    cur.execute("SELECT album_id, title FROM albums ORDER BY title")
    albums = cur.fetchall()
    cur.close(); conn.close()

    artist_opts = "".join(f'<option value="{a["artist_id"]}">{a["name"]}</option>' for a in artists)
    album_opts  = '<option value="">— None —</option>' + "".join(
        f'<option value="{a["album_id"]}">{a["title"]}</option>' for a in albums)

    body = f"""
    <h1>Add Song</h1>
    <div class="card">
      <form method="post" action="/songs/create">
        <div class="form-grid">
          <div class="form-group" style="grid-column:1/-1">
            <label>Title</label>
            <input name="title" required placeholder="Song title">
          </div>
          <div class="form-group">
            <label>Artist (from database)</label>
            <select name="artist_id" required>{artist_opts}</select>
          </div>
          <div class="form-group">
            <label>Album (from database)</label>
            <select name="album_id">{album_opts}</select>
          </div>
          <div class="form-group">
            <label>Duration (seconds)</label>
            <input name="duration_sec" type="number" min="1" placeholder="e.g. 213">
          </div>
        </div>
        <div class="btn-row">
          <button class="btn btn-primary" type="submit">Save Song</button>
          <a class="btn btn-ghost" href="/">Cancel</a>
        </div>
      </form>
    </div>"""
    return page(body)


@app.post("/songs/create")
def songs_create(
    title: str = Form(...),
    artist_id: int = Form(...),
    album_id: str = Form(""),
    duration_sec: str = Form(""),
):
    conn = get_conn()
    # READ_COMMITTED: sufficient for a simple single-row insert.
    # We only need to ensure the artist and album FKs exist at the moment
    # of insert — no multi-step read that needs to stay consistent.
    set_isolation(conn, "READ_COMMITTED")
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO songs (title, artist_id, album_id, duration_sec) VALUES (%s,%s,%s,%s)",
            (title, artist_id, int(album_id) if album_id else None, int(duration_sec) if duration_sec else None)
        )
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        cur.close(); conn.close()
    return HTMLResponse(status_code=302, headers={"Location": "/?msg=Song+added+successfully"})


@app.get("/songs/edit/{song_id}", response_class=HTMLResponse)
def songs_edit(song_id: int):
    conn = get_conn()
    cur  = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cur.execute("SELECT * FROM songs WHERE song_id=%s", (song_id,))
    song = cur.fetchone()
    if not song: cur.close(); conn.close(); raise HTTPException(404, "Song not found")
    cur.execute("SELECT artist_id, name FROM artists ORDER BY name")
    artists = cur.fetchall()
    cur.execute("SELECT album_id, title FROM albums ORDER BY title")
    albums = cur.fetchall()
    cur.close(); conn.close()

    def sel_a(a): return "selected" if a["artist_id"] == song["artist_id"] else ""
    def sel_b(b): return "selected" if b["album_id"]  == song["album_id"]  else ""
    artist_opts = "".join(f'<option value="{a["artist_id"]}" {sel_a(a)}>{a["name"]}</option>' for a in artists)
    album_opts  = f'<option value="" {"selected" if not song["album_id"] else ""}>— None —</option>' + \
                  "".join(f'<option value="{b["album_id"]}" {sel_b(b)}>{b["title"]}</option>' for b in albums)

    body = f"""
    <h1>Edit Song</h1>
    <div class="card">
      <form method="post" action="/songs/update/{song_id}">
        <div class="form-grid">
          <div class="form-group" style="grid-column:1/-1">
            <label>Title</label>
            <input name="title" value="{song['title']}" required>
          </div>
          <div class="form-group">
            <label>Artist</label>
            <select name="artist_id" required>{artist_opts}</select>
          </div>
          <div class="form-group">
            <label>Album</label>
            <select name="album_id">{album_opts}</select>
          </div>
          <div class="form-group">
            <label>Duration (seconds)</label>
            <input name="duration_sec" type="number" value="{song['duration_sec'] or ''}">
          </div>
        </div>
        <div class="btn-row">
          <button class="btn btn-primary" type="submit">Update</button>
          <a class="btn btn-ghost" href="/">Cancel</a>
        </div>
      </form>
    </div>"""
    return page(body)


@app.post("/songs/update/{song_id}")
def songs_update(
    song_id: int,
    title: str = Form(...),
    artist_id: int = Form(...),
    album_id: str = Form(""),
    duration_sec: str = Form(""),
):
    conn = get_conn()
    # READ_COMMITTED: sufficient for a single-row update.
    set_isolation(conn, "READ_COMMITTED")
    cur = conn.cursor()
    try:
        cur.execute(
            "UPDATE songs SET title=%s, artist_id=%s, album_id=%s, duration_sec=%s WHERE song_id=%s",
            (title, artist_id, int(album_id) if album_id else None, int(duration_sec) if duration_sec else None, song_id)
        )
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        cur.close(); conn.close()
    return HTMLResponse(status_code=302, headers={"Location": "/?msg=Song+updated"})


@app.post("/songs/delete/{song_id}")
def songs_delete(song_id: int):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("DELETE FROM songs WHERE song_id=%s", (song_id,))
    conn.commit(); cur.close(); conn.close()
    return HTMLResponse(status_code=302, headers={"Location": "/?msg=Song+deleted"})


# ═════════════════════════════════════════════════════════════════════════════
#  ARTISTS
# ═════════════════════════════════════════════════════════════════════════════
@app.get("/artists", response_class=HTMLResponse)
def artists_page(msg: str = ""):
    conn = get_conn()
    cur  = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cur.execute("""
        SELECT ar.artist_id, ar.name, ar.genre, ar.country, ar.followers,
               COUNT(DISTINCT al.album_id) AS album_count,
               COUNT(DISTINCT s.song_id)   AS song_count
        FROM artists ar
        LEFT JOIN albums al ON al.artist_id = ar.artist_id
        LEFT JOIN songs  s  ON s.artist_id  = ar.artist_id
        GROUP BY ar.artist_id ORDER BY ar.name
    """)
    artists = cur.fetchall()
    cur.close(); conn.close()

    rows = "".join(f"""
        <tr>
          <td>{a['artist_id']}</td>
          <td><strong>{a['name']}</strong></td>
          <td><span class="badge badge-purple">{a['genre'] or '—'}</span></td>
          <td>{a['country'] or '—'}</td>
          <td>{a['followers'] or '—'}M</td>
          <td>{a['album_count']}</td>
          <td>{a['song_count']}</td>
          <td>
            <div style="display:flex;gap:.4rem">
              <a class="btn btn-ghost" href="/artists/edit/{a['artist_id']}">Edit</a>
              <form method="post" action="/artists/delete/{a['artist_id']}" onsubmit="return confirm('Delete artist and all their songs/albums?')">
                <button class="btn btn-danger">Delete</button>
              </form>
            </div>
          </td>
        </tr>""" for a in artists)

    flash = f'<div class="flash flash-ok">{msg}</div>' if msg else ""
    body = f"""
    <div class="sec-header">
      <h1>Artists</h1>
      <a class="btn btn-primary" href="/artists/new">+ Add Artist</a>
    </div>
    {flash}
    <div class="card"><div class="table-wrap"><table>
      <thead><tr><th>#</th><th>Name</th><th>Genre</th><th>Country</th><th>Followers</th><th>Albums</th><th>Songs</th><th>Actions</th></tr></thead>
      <tbody>{rows}</tbody>
    </table></div></div>"""
    return page(body)


@app.get("/artists/new", response_class=HTMLResponse)
def artists_new():
    body = """
    <h1>Add Artist</h1>
    <div class="card">
      <form method="post" action="/artists/create">
        <div class="form-grid">
          <div class="form-group" style="grid-column:1/-1">
            <label>Name</label><input name="name" required placeholder="Artist name">
          </div>
          <div class="form-group">
            <label>Genre</label><input name="genre" placeholder="e.g. Pop">
          </div>
          <div class="form-group">
            <label>Country</label><input name="country" placeholder="e.g. USA">
          </div>
          <div class="form-group">
            <label>Followers (millions)</label>
            <input name="followers" type="number" step="0.1" placeholder="e.g. 24.5">
          </div>
        </div>
        <div class="btn-row">
          <button class="btn btn-primary" type="submit">Save Artist</button>
          <a class="btn btn-ghost" href="/artists">Cancel</a>
        </div>
      </form>
    </div>"""
    return page(body)


@app.post("/artists/create")
def artists_create(
    name: str = Form(...),
    genre: str = Form(""),
    country: str = Form(""),
    followers: str = Form(""),
):
    conn = get_conn(); cur = conn.cursor()
    cur.execute(
        "INSERT INTO artists (name, genre, country, followers) VALUES (%s,%s,%s,%s)",
        (name, genre or None, country or None, float(followers) if followers else None)
    )
    conn.commit(); cur.close(); conn.close()
    return HTMLResponse(status_code=302, headers={"Location": "/artists?msg=Artist+added"})


@app.get("/artists/edit/{artist_id}", response_class=HTMLResponse)
def artists_edit(artist_id: int):
    conn = get_conn()
    cur  = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cur.execute("SELECT * FROM artists WHERE artist_id=%s", (artist_id,))
    a = cur.fetchone(); cur.close(); conn.close()
    if not a: raise HTTPException(404)
    body = f"""
    <h1>Edit Artist</h1>
    <div class="card">
      <form method="post" action="/artists/update/{artist_id}">
        <div class="form-grid">
          <div class="form-group" style="grid-column:1/-1">
            <label>Name</label><input name="name" value="{a['name']}" required>
          </div>
          <div class="form-group">
            <label>Genre</label><input name="genre" value="{a['genre'] or ''}">
          </div>
          <div class="form-group">
            <label>Country</label><input name="country" value="{a['country'] or ''}">
          </div>
          <div class="form-group">
            <label>Followers (millions)</label>
            <input name="followers" type="number" step="0.1" value="{a['followers'] or ''}">
          </div>
        </div>
        <div class="btn-row">
          <button class="btn btn-primary" type="submit">Update</button>
          <a class="btn btn-ghost" href="/artists">Cancel</a>
        </div>
      </form>
    </div>"""
    return page(body)


@app.post("/artists/update/{artist_id}")
def artists_update(artist_id: int, name: str=Form(...), genre: str=Form(""),
                   country: str=Form(""), followers: str=Form("")):
    conn = get_conn(); cur = conn.cursor()
    cur.execute(
        "UPDATE artists SET name=%s, genre=%s, country=%s, followers=%s WHERE artist_id=%s",
        (name, genre or None, country or None, float(followers) if followers else None, artist_id)
    )
    conn.commit(); cur.close(); conn.close()
    return HTMLResponse(status_code=302, headers={"Location": "/artists?msg=Artist+updated"})


@app.post("/artists/delete/{artist_id}")
def artists_delete(artist_id: int):
    conn = get_conn()
    # SERIALIZABLE: deleting an artist cascades to their albums, songs, and
    # playlist_songs. Serializable ensures the entire cascade is one fully
    # consistent unit — no concurrent transaction can insert a song for this
    # artist between the cascade steps.
    set_isolation(conn, "SERIALIZABLE")
    cur = conn.cursor()
    try:
        cur.execute("DELETE FROM artists WHERE artist_id=%s", (artist_id,))
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        cur.close(); conn.close()
    return HTMLResponse(status_code=302, headers={"Location": "/artists?msg=Artist+deleted"})


# ═════════════════════════════════════════════════════════════════════════════
#  ALBUMS
# ═════════════════════════════════════════════════════════════════════════════
@app.get("/albums", response_class=HTMLResponse)
def albums_page(msg: str = ""):
    conn = get_conn()
    cur  = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cur.execute("""
        SELECT al.album_id, al.title, ar.name AS artist, al.release_year, al.label,
               COUNT(s.song_id) AS track_count
        FROM albums al
        JOIN artists ar ON ar.artist_id = al.artist_id
        LEFT JOIN songs s ON s.album_id = al.album_id
        GROUP BY al.album_id, ar.name ORDER BY al.release_year DESC
    """)
    albums = cur.fetchall()
    cur.close(); conn.close()

    rows = "".join(f"""
        <tr>
          <td>{a['album_id']}</td>
          <td><strong>{a['title']}</strong></td>
          <td>{a['artist']}</td>
          <td>{a['release_year'] or '—'}</td>
          <td>{a['label'] or '—'}</td>
          <td>{a['track_count']}</td>
          <td>
            <div style="display:flex;gap:.4rem">
              <a class="btn btn-ghost" href="/albums/edit/{a['album_id']}">Edit</a>
              <form method="post" action="/albums/delete/{a['album_id']}" onsubmit="return confirm('Delete album?')">
                <button class="btn btn-danger">Delete</button>
              </form>
            </div>
          </td>
        </tr>""" for a in albums)

    flash = f'<div class="flash flash-ok">{msg}</div>' if msg else ""
    body = f"""
    <div class="sec-header">
      <h1>Albums</h1>
      <a class="btn btn-primary" href="/albums/new">+ Add Album</a>
    </div>
    {flash}
    <div class="card"><div class="table-wrap"><table>
      <thead><tr><th>#</th><th>Title</th><th>Artist</th><th>Year</th><th>Label</th><th>Tracks</th><th>Actions</th></tr></thead>
      <tbody>{rows}</tbody>
    </table></div></div>"""
    return page(body)


@app.get("/albums/new", response_class=HTMLResponse)
def albums_new():
    conn = get_conn()
    cur  = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cur.execute("SELECT artist_id, name FROM artists ORDER BY name")
    artists = cur.fetchall(); cur.close(); conn.close()
    opts = "".join(f'<option value="{a["artist_id"]}">{a["name"]}</option>' for a in artists)
    body = f"""
    <h1>Add Album</h1>
    <div class="card">
      <form method="post" action="/albums/create">
        <div class="form-grid">
          <div class="form-group" style="grid-column:1/-1">
            <label>Title</label><input name="title" required placeholder="Album title">
          </div>
          <div class="form-group">
            <label>Artist (from database)</label>
            <select name="artist_id" required>{opts}</select>
          </div>
          <div class="form-group">
            <label>Release year</label><input name="release_year" type="number" placeholder="e.g. 2023">
          </div>
          <div class="form-group">
            <label>Label</label><input name="label" placeholder="Record label">
          </div>
        </div>
        <div class="btn-row">
          <button class="btn btn-primary" type="submit">Save Album</button>
          <a class="btn btn-ghost" href="/albums">Cancel</a>
        </div>
      </form>
    </div>"""
    return page(body)


@app.post("/albums/create")
def albums_create(title: str=Form(...), artist_id: int=Form(...),
                  release_year: str=Form(""), label: str=Form("")):
    conn = get_conn(); cur = conn.cursor()
    cur.execute(
        "INSERT INTO albums (title, artist_id, release_year, label) VALUES (%s,%s,%s,%s)",
        (title, artist_id, int(release_year) if release_year else None, label or None)
    )
    conn.commit(); cur.close(); conn.close()
    return HTMLResponse(status_code=302, headers={"Location": "/albums?msg=Album+added"})


@app.get("/albums/edit/{album_id}", response_class=HTMLResponse)
def albums_edit(album_id: int):
    conn = get_conn()
    cur  = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cur.execute("SELECT * FROM albums WHERE album_id=%s", (album_id,))
    al = cur.fetchone()
    cur.execute("SELECT artist_id, name FROM artists ORDER BY name")
    artists = cur.fetchall(); cur.close(); conn.close()
    if not al: raise HTTPException(404)
    def sel(a): return "selected" if a["artist_id"]==al["artist_id"] else ""
    opts = "".join(f'<option value="{a["artist_id"]}" {sel(a)}>{a["name"]}</option>' for a in artists)
    body = f"""
    <h1>Edit Album</h1>
    <div class="card">
      <form method="post" action="/albums/update/{album_id}">
        <div class="form-grid">
          <div class="form-group" style="grid-column:1/-1">
            <label>Title</label><input name="title" value="{al['title']}" required>
          </div>
          <div class="form-group">
            <label>Artist</label><select name="artist_id">{opts}</select>
          </div>
          <div class="form-group">
            <label>Release year</label><input name="release_year" type="number" value="{al['release_year'] or ''}">
          </div>
          <div class="form-group">
            <label>Label</label><input name="label" value="{al['label'] or ''}">
          </div>
        </div>
        <div class="btn-row">
          <button class="btn btn-primary" type="submit">Update</button>
          <a class="btn btn-ghost" href="/albums">Cancel</a>
        </div>
      </form>
    </div>"""
    return page(body)


@app.post("/albums/update/{album_id}")
def albums_update(album_id: int, title: str=Form(...), artist_id: int=Form(...),
                  release_year: str=Form(""), label: str=Form("")):
    conn = get_conn(); cur = conn.cursor()
    cur.execute(
        "UPDATE albums SET title=%s, artist_id=%s, release_year=%s, label=%s WHERE album_id=%s",
        (title, artist_id, int(release_year) if release_year else None, label or None, album_id)
    )
    conn.commit(); cur.close(); conn.close()
    return HTMLResponse(status_code=302, headers={"Location": "/albums?msg=Album+updated"})


@app.post("/albums/delete/{album_id}")
def albums_delete(album_id: int):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("DELETE FROM albums WHERE album_id=%s", (album_id,))
    conn.commit(); cur.close(); conn.close()
    return HTMLResponse(status_code=302, headers={"Location": "/albums?msg=Album+deleted"})


# ═════════════════════════════════════════════════════════════════════════════
#  PLAYLISTS
# ═════════════════════════════════════════════════════════════════════════════
@app.get("/playlists", response_class=HTMLResponse)
def playlists_page(msg: str = ""):
    conn = get_conn()
    cur  = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cur.execute("""
        SELECT p.playlist_id, p.name, p.description, p.created_at,
               COUNT(ps.song_id) AS track_count
        FROM playlists p
        LEFT JOIN playlist_songs ps ON ps.playlist_id = p.playlist_id
        GROUP BY p.playlist_id ORDER BY p.created_at DESC
    """)
    playlists = cur.fetchall(); cur.close(); conn.close()

    rows = "".join(f"""
        <tr>
          <td>{p['playlist_id']}</td>
          <td><strong>{p['name']}</strong></td>
          <td class="muted">{p['description'] or '—'}</td>
          <td>{p['track_count']} tracks</td>
          <td>
            <div style="display:flex;gap:.4rem">
              <a class="btn btn-ghost" href="/playlists/{p['playlist_id']}">View</a>
              <a class="btn btn-ghost" href="/playlists/edit/{p['playlist_id']}">Edit</a>
              <form method="post" action="/playlists/delete/{p['playlist_id']}" onsubmit="return confirm('Delete playlist?')">
                <button class="btn btn-danger">Delete</button>
              </form>
            </div>
          </td>
        </tr>""" for p in playlists)

    flash = f'<div class="flash flash-ok">{msg}</div>' if msg else ""
    body = f"""
    <div class="sec-header">
      <h1>Playlists</h1>
      <a class="btn btn-primary" href="/playlists/new">+ New Playlist</a>
    </div>
    {flash}
    <div class="card"><div class="table-wrap"><table>
      <thead><tr><th>#</th><th>Name</th><th>Description</th><th>Tracks</th><th>Actions</th></tr></thead>
      <tbody>{rows}</tbody>
    </table></div></div>"""
    return page(body)


@app.get("/playlists/new", response_class=HTMLResponse)
def playlists_new():
    body = """
    <h1>New Playlist</h1>
    <div class="card">
      <form method="post" action="/playlists/create">
        <div class="form-grid">
          <div class="form-group" style="grid-column:1/-1">
            <label>Name</label><input name="name" required placeholder="Playlist name">
          </div>
          <div class="form-group" style="grid-column:1/-1">
            <label>Description</label>
            <textarea name="description" rows="2" placeholder="Optional description"></textarea>
          </div>
        </div>
        <div class="btn-row">
          <button class="btn btn-primary" type="submit">Create</button>
          <a class="btn btn-ghost" href="/playlists">Cancel</a>
        </div>
      </form>
    </div>"""
    return page(body)


@app.post("/playlists/create")
def playlists_create(name: str = Form(...), description: str = Form("")):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("INSERT INTO playlists (name, description) VALUES (%s,%s)", (name, description or None))
    conn.commit(); cur.close(); conn.close()
    return HTMLResponse(status_code=302, headers={"Location": "/playlists?msg=Playlist+created"})


# NOTE: /playlists/new must be defined BEFORE /playlists/{playlist_id}
# otherwise FastAPI matches "new" as a playlist_id and throws a 422 error
@app.get("/playlists/{playlist_id}", response_class=HTMLResponse)
def playlist_detail(playlist_id: int, msg: str = ""):
    conn = get_conn()
    cur  = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cur.execute("SELECT * FROM playlists WHERE playlist_id=%s", (playlist_id,))
    pl = cur.fetchone()
    if not pl: raise HTTPException(404)
    cur.execute("""
        SELECT ps.position, s.song_id, s.title, ar.name AS artist, s.duration_sec
        FROM playlist_songs ps
        JOIN songs   s  ON s.song_id    = ps.song_id
        JOIN artists ar ON ar.artist_id = s.artist_id
        WHERE ps.playlist_id=%s ORDER BY ps.position
    """, (playlist_id,))
    tracks = cur.fetchall()
    # Songs not yet in this playlist — built dynamically from DB (requirement 2c)
    cur.execute("""
        SELECT s.song_id, s.title, ar.name AS artist FROM songs s
        JOIN artists ar ON ar.artist_id = s.artist_id
        WHERE s.song_id NOT IN (
            SELECT song_id FROM playlist_songs WHERE playlist_id=%s
        ) ORDER BY s.title
    """, (playlist_id,))
    available = cur.fetchall(); cur.close(); conn.close()

    def fmt(sec):
        if sec is None: return "—"
        return f"{sec//60}:{sec%60:02d}"

    rows = "".join(f"""
        <tr>
          <td class="muted">{t['position']}</td>
          <td>{t['title']}</td>
          <td>{t['artist']}</td>
          <td>{fmt(t['duration_sec'])}</td>
          <td>
            <form method="post" action="/playlists/{playlist_id}/remove/{t['song_id']}">
              <button class="btn btn-danger" style="padding:.3rem .7rem;font-size:.8rem">Remove</button>
            </form>
          </td>
        </tr>""" for t in tracks)

    song_opts = "".join(
        f'<option value="{s["song_id"]}">{s["title"]} — {s["artist"]}</option>' for s in available)
    flash = f'<div class="flash flash-ok">{msg}</div>' if msg else ""
    body = f"""
    <div class="sec-header">
      <h1>{pl['name']}</h1>
      <a class="btn btn-ghost" href="/playlists">← Playlists</a>
    </div>
    {flash}
    <p class="muted" style="margin-bottom:1.5rem">{pl['description'] or ''}</p>
    <div class="card">
      <h2>Add Song (from database)</h2>
      <form method="post" action="/playlists/{playlist_id}/add" style="display:flex;gap:.75rem;align-items:flex-end;flex-wrap:wrap">
        <div class="form-group" style="flex:1;min-width:220px">
          <label>Song</label>
          <select name="song_id">{"".join(song_opts) or '<option disabled>All songs already added</option>'}</select>
        </div>
        <button class="btn btn-primary" type="submit" {"disabled" if not available else ""}>Add to Playlist</button>
      </form>
    </div>
    <div class="card"><div class="table-wrap"><table>
      <thead><tr><th>#</th><th>Title</th><th>Artist</th><th>Duration</th><th></th></tr></thead>
      <tbody>{rows or '<tr><td colspan="5" class="muted" style="text-align:center;padding:2rem">No tracks yet.</td></tr>'}</tbody>
    </table></div></div>"""
    return page(body)


@app.post("/playlists/{playlist_id}/add")
def playlist_add_song(playlist_id: int, song_id: int = Form(...)):
    conn = get_conn()
    # REPEATABLE_READ: prevents two concurrent users from reading the same
    # MAX(position) and inserting songs with duplicate position numbers.
    # The SELECT and INSERT are wrapped in one atomic transaction.
    set_isolation(conn, "REPEATABLE_READ")
    cur = conn.cursor()
    try:
        cur.execute(
            "SELECT COALESCE(MAX(position),0)+1 FROM playlist_songs WHERE playlist_id=%s",
            (playlist_id,)
        )
        pos = cur.fetchone()[0]
        cur.execute(
            "INSERT INTO playlist_songs (playlist_id, song_id, position) VALUES (%s,%s,%s) ON CONFLICT DO NOTHING",
            (playlist_id, song_id, pos)
        )
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        cur.close(); conn.close()
    return HTMLResponse(status_code=302, headers={"Location": f"/playlists/{playlist_id}?msg=Song+added"})


@app.post("/playlists/{playlist_id}/remove/{song_id}")
def playlist_remove_song(playlist_id: int, song_id: int):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("DELETE FROM playlist_songs WHERE playlist_id=%s AND song_id=%s", (playlist_id, song_id))
    conn.commit(); cur.close(); conn.close()
    return HTMLResponse(status_code=302, headers={"Location": f"/playlists/{playlist_id}?msg=Song+removed"})


@app.get("/playlists/edit/{playlist_id}", response_class=HTMLResponse)
def playlists_edit(playlist_id: int):
    conn = get_conn()
    cur  = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
    cur.execute("SELECT * FROM playlists WHERE playlist_id=%s", (playlist_id,))
    pl = cur.fetchone(); cur.close(); conn.close()
    if not pl: raise HTTPException(404)
    body = f"""
    <h1>Edit Playlist</h1>
    <div class="card">
      <form method="post" action="/playlists/update/{playlist_id}">
        <div class="form-grid">
          <div class="form-group" style="grid-column:1/-1">
            <label>Name</label><input name="name" value="{pl['name']}" required>
          </div>
          <div class="form-group" style="grid-column:1/-1">
            <label>Description</label>
            <textarea name="description" rows="2">{pl['description'] or ''}</textarea>
          </div>
        </div>
        <div class="btn-row">
          <button class="btn btn-primary" type="submit">Update</button>
          <a class="btn btn-ghost" href="/playlists">Cancel</a>
        </div>
      </form>
    </div>"""
    return page(body)


@app.post("/playlists/update/{playlist_id}")
def playlists_update(playlist_id: int, name: str = Form(...), description: str = Form("")):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("UPDATE playlists SET name=%s, description=%s WHERE playlist_id=%s",
                (name, description or None, playlist_id))
    conn.commit(); cur.close(); conn.close()
    return HTMLResponse(status_code=302, headers={"Location": "/playlists?msg=Playlist+updated"})


@app.post("/playlists/delete/{playlist_id}")
def playlists_delete(playlist_id: int):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("DELETE FROM playlists WHERE playlist_id=%s", (playlist_id,))
    conn.commit(); cur.close(); conn.close()
    return HTMLResponse(status_code=302, headers={"Location": "/playlists?msg=Playlist+deleted"})


# ═════════════════════════════════════════════════════════════════════════════
#  REPORT
# ═════════════════════════════════════════════════════════════════════════════
@app.get("/report", response_class=HTMLResponse)
def report_page(
    genre: str = "",
    country: str = "",
    min_year: str = "",
    max_year: str = "",
):
    # Safely convert year strings — blank or non-numeric becomes None
    min_yr = int(min_year) if min_year and min_year.strip().lstrip('-').isdigit() else None
    max_yr = int(max_year) if max_year and max_year.strip().lstrip('-').isdigit() else None

    conn = get_conn()
    cur  = conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor)

    # Dynamic drop-downs built from DB (requirement 2c)
    cur.execute("SELECT DISTINCT genre FROM artists WHERE genre IS NOT NULL ORDER BY genre")
    genres = [r["genre"] for r in cur.fetchall()]

    cur.execute("SELECT DISTINCT country FROM artists WHERE country IS NOT NULL ORDER BY country")
    countries = [r["country"] for r in cur.fetchall()]

    where  = ["1=1"]
    params: list = []
    if genre:
        where.append("ar.genre = %s")
        params.append(genre)
    if country:
        where.append("ar.country = %s")
        params.append(country)
    if min_yr:
        where.append("al.release_year >= %s")
        params.append(min_yr)
    if max_yr:
        where.append("al.release_year <= %s")
        params.append(max_yr)

    cur.execute(f"""
        SELECT ar.name AS artist, ar.genre, ar.country, al.title AS album,
               al.release_year, s.title AS song, s.duration_sec
        FROM songs s
        JOIN artists ar ON ar.artist_id = s.artist_id
        LEFT JOIN albums al ON al.album_id = s.album_id
        WHERE {' AND '.join(where)}
        ORDER BY al.release_year DESC, ar.name, s.title
    """, params)
    rows_data = cur.fetchall()

    # Summary stats
    cur.execute(f"""
        SELECT COUNT(s.song_id)                  AS total_songs,
               COUNT(DISTINCT s.artist_id)       AS total_artists,
               COUNT(DISTINCT s.album_id)        AS total_albums,
               COALESCE(SUM(s.duration_sec), 0)  AS total_sec
        FROM songs s
        JOIN artists ar ON ar.artist_id = s.artist_id
        LEFT JOIN albums al ON al.album_id = s.album_id
        WHERE {' AND '.join(where)}
    """, params)
    stats = cur.fetchone()
    cur.close(); conn.close()

    def fmt(sec):
        if not sec: return "0:00"
        return f"{sec//60}:{sec%60:02d}"

    genre_opts   = '<option value="">All Genres</option>' + "".join(
        f'<option value="{g}" {"selected" if g==genre else ""}>{g}</option>' for g in genres)
    country_opts = '<option value="">All Countries</option>' + "".join(
        f'<option value="{c}" {"selected" if c==country else ""}>{c}</option>' for c in countries)

    total_min = int(stats['total_sec']) // 60

    rows_html = "".join(f"""
        <tr>
          <td>{r['artist']}</td>
          <td><span class="badge badge-purple">{r['genre'] or '—'}</span></td>
          <td>{r['country'] or '—'}</td>
          <td>{r['album'] or '—'}</td>
          <td>{r['release_year'] or '—'}</td>
          <td>{r['song']}</td>
          <td>{fmt(r['duration_sec'])}</td>
        </tr>""" for r in rows_data)

    body = f"""
    <h1>Library Report</h1>
    <div class="card">
      <h2>Filters</h2>
      <form method="get" action="/report">
        <div class="filter-bar">
          <div class="form-group">
            <label>Genre (from DB)</label>
            <select name="genre">{genre_opts}</select>
          </div>
          <div class="form-group">
            <label>Country (from DB)</label>
            <select name="country">{country_opts}</select>
          </div>
          <div class="form-group">
            <label>Min release year</label>
            <input name="min_year" type="number" value="{min_year}" placeholder="e.g. 2019">
          </div>
          <div class="form-group">
            <label>Max release year</label>
            <input name="max_year" type="number" value="{max_year}" placeholder="e.g. 2024">
          </div>
        </div>
        <div class="btn-row">
          <button class="btn btn-primary" type="submit">Generate Report</button>
          <a class="btn btn-ghost" href="/report">Clear</a>
        </div>
      </form>
    </div>

    <div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:1rem;margin-bottom:1.5rem">
      <div class="card" style="margin:0;text-align:center">
        <div style="font-size:1.8rem;font-weight:700;color:var(--accent2)">{stats['total_songs']}</div>
        <div class="muted" style="font-size:.85rem">Songs matched</div>
      </div>
      <div class="card" style="margin:0;text-align:center">
        <div style="font-size:1.8rem;font-weight:700;color:var(--accent2)">{stats['total_artists']}</div>
        <div class="muted" style="font-size:.85rem">Artists</div>
      </div>
      <div class="card" style="margin:0;text-align:center">
        <div style="font-size:1.8rem;font-weight:700;color:var(--accent2)">{stats['total_albums']}</div>
        <div class="muted" style="font-size:.85rem">Albums</div>
      </div>
      <div class="card" style="margin:0;text-align:center">
        <div style="font-size:1.8rem;font-weight:700;color:var(--accent2)">{total_min} min</div>
        <div class="muted" style="font-size:.85rem">Total runtime</div>
      </div>
    </div>

    <div class="card"><div class="table-wrap"><table>
      <thead><tr>
        <th>Artist</th><th>Genre</th><th>Country</th><th>Album</th>
        <th>Year</th><th>Song</th><th>Duration</th>
      </tr></thead>
      <tbody>{rows_html or '<tr><td colspan="7" class="muted" style="text-align:center;padding:2rem">No results.</td></tr>'}</tbody>
    </table></div></div>"""
    return page(body)