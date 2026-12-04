# Quick Note App

A simple note-taking web app built with Flask and SQLite. Write, edit, and delete notes in the browser. Notes are saved in a local database, so they stay even after you close the app.

## Features

- Add a note
- Edit a note
- Delete a note
- Notes saved permanently (SQLite)

## Tech Stack

- **Backend:** Python, Flask
- **Database:** SQLite
- **Frontend:** HTML, CSS, JavaScript

## Project Structure

```
quick-note-app/
├── app.py              # Flask server and API routes
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html      # Web page
└── notes.db            # Created automatically on first run
```

## Setup and Run

**Requirement:** Python 3.8 or higher

1. Clone the repository and open the folder:
   ```bash
   git clone https://github.com/kamali07official-jpg/Quick-Note.git
   cd Quick-Note
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # Mac/Linux
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Start the app:
   ```bash
   python app.py
   ```

5. Open in your browser: **http://127.0.0.1:5000**

Press `Ctrl+C` in the terminal to stop the server.

## API Endpoints

| Method | Route          | Action          |
|--------|----------------|-----------------|
| GET    | `/notes`       | Get all notes   |
| POST   | `/notes`       | Add a note      |
| PUT    | `/notes/<id>`  | Edit a note     |
| DELETE | `/notes/<id>`  | Delete a note   |

## Troubleshooting

- **`python` not found:** try `python3`.
- **Port 5000 already in use:** change the last line of `app.py` to `app.run(debug=True, port=5001)`.
- **`ModuleNotFoundError: flask`:** activate the virtual environment and run `pip install -r requirements.txt` again.
