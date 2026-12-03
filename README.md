# Quick Note Application

Single-page app: write a note → sent to a Python (Flask) backend → stored in SQLite → shown on the same page.

## Tech
- Frontend: HTML, CSS, JavaScript (fetch API)
- Backend: Python + Flask
- Database: SQLite (`notes.db`, auto-created)

## Run
```bash
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

## API
| Method | Route | Purpose |
|--------|-------|---------|
| GET | /notes | List all notes |
| POST | /notes | Add a note `{content}` |
| PUT | /notes/<id> | Edit a note |
| DELETE | /notes/<id> | Delete a note |

## Request-response flow
Save click → `fetch(POST /notes)` → Flask inserts into SQLite → page calls `GET /notes` → list re-renders.
