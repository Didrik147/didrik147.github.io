# Fuglekort – Flask

## Setup

```bash
pip install -r requirements.txt
```

## Bird images

Place your `.JPG` files (e.g. `Blåmeis.JPG`) in:

```
static/bilder/
```

The filenames must match the `name` column in the spreadsheet exactly (case-sensitive).

## Run

```bash
python app.py
```

Then open http://127.0.0.1:5000 in your browser.

## Project structure

```
fuglekort/
├── app.py                  # Flask app – fetches CSV, renders template
├── requirements.txt
├── templates/
│   └── index.html          # Jinja2 template (replaces the old script.js DOM logic)
└── static/
    ├── css/
    │   └── style.css
    └── bilder/             # Put your bird JPGs here
        └── Blåmeis.JPG
```
