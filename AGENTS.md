# AGENTS.md

## What it does
`calculadora_unicornio/` is a Flask web calculator (add, subtract, multiply, divide) with a unicorn theme.

## Structure
- `calculadora_unicornio/app.py`: single route `/` (GET/POST).
- `calculadora_unicornio/templates/calculadora.html`, `static/estilo.css`.
- `calculadora_unicornio/requirements.txt`: Flask 3.1.3 plus pinned transitive deps.
- `calculadora_unicornio/tests/test_app.py`: pytest tests for `/`.
- `LICENSE`: MIT-0.

## Commands
```bash
cd calculadora_unicornio
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
flask --app app run --port 5001     # or: python app.py (port 5000)
```
Tests: `pip install pytest && python -m pytest` (run inside `calculadora_unicornio/`; pytest is not in requirements.txt). No build, no deploy. No env vars or accounts required.

## Conventions
- Python 3.10+ (required by click 8.5.1). Verified on 3.10 and 3.11.
- Debug mode is off by default. `python app.py` enables it only with `FLASK_DEBUG=1` and always binds 127.0.0.1. Never run with `host=0.0.0.0` and debug.
- macOS 12+ AirPlay Receiver uses port 5000; use `--port 5001`.

## State
- Flask 2.0.1 -> 3.1.3 so the app starts again; transitive deps pinned.
- Invalid, empty, NaN and infinite input shows a message instead of HTTP 500. Overflowing results show a message instead of `inf`.
