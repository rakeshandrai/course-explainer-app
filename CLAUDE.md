# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A minimal Flask web app that displays a list of courses and a detail page for each. Course data is hard-coded in memory — no database.

## Commands

```bash
# Setup
python -m venv venv
venv\Scripts\activate            # Windows
pip install -r requirements.txt

# Run
python src/app.py
# App runs at http://127.0.0.1:5000 in debug mode

# Test
python -m unittest discover -s tests
```

## Architecture

Classic server-rendered Flask MVC app:

- `src/app.py` — Flask app factory and entry point; registers two URL rules (`/` and `/course/<course_id>`)
- `src/views.py` — View functions: `index()` and `course(course_id)`
- `src/models.py` — `Course` dataclass + hard-coded list of 3 courses
- `src/templates/` — Jinja2 templates (`layout.html` base, `index.html`, `course.html`)
- `tests/test_app.py` — Two smoke tests using Flask's test client

## Gotchas

- `views.py` currently passes only the raw `course_id` string to the template without looking up the course from `models.py` — the `courses` list in `models.py` is defined but not consumed by any view.
- `python-dotenv` is installed but `load_dotenv()` is never called in `app.py`, and no `.env` file exists in the repo.
