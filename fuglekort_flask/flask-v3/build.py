"""Render templates/index.html with Jinja into a static dist/ folder."""
import shutil
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from app import fetch_birds  # reuse the existing spreadsheet logic

ROOT = Path(__file__).parent
OUT = ROOT / "dist"


def static_url_for(endpoint, filename=""):
    """Stand-in for Flask's url_for('static', ...) -> relative path."""
    return f"static/{filename}"


def build():
    env = Environment(
        loader=FileSystemLoader(ROOT / "templates"),
        autoescape=select_autoescape(["html"]),  # same as Flask
    )
    env.globals["url_for"] = static_url_for

    html = env.get_template("index.html").render(birds=fetch_birds())

    OUT.mkdir(exist_ok=True)
    (OUT / "index.html").write_text(html, encoding="utf-8")
    shutil.copytree(ROOT / "static", OUT / "static", dirs_exist_ok=True)
    print(f"Wrote {OUT / 'index.html'}")


if __name__ == "__main__":
    build()