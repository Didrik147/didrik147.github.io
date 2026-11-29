from flask import Flask, render_template
import csv
import requests
import io

app = Flask(__name__)

SPREADSHEET_URL = (
    "https://docs.google.com/spreadsheets/d/e/"
    "2PACX-1vTNeV8IOdFb29xK4JS0tvnTk4uijz0DQ80XOqRqyaonYOzhhUdxmUApJwHjePNk9GCfA8MKSI78g79H"
    "/pub?gid=310952346&single=true&output=csv"
)

EXCLUDED_BIRDS = {"Lomvi", "Spettmeis", "Gravand", "Rødstrupe"}


def fetch_birds():
    response = requests.get(SPREADSHEET_URL)
    response.encoding = "utf-8"
    reader = csv.DictReader(io.StringIO(response.text))
    birds = []
    for row in reader:
        if row.get("name") in EXCLUDED_BIRDS:
            continue
        # Coerce numeric-looking fields
        for field in ("cost", "power"):
            try:
                row[field] = int(row[field])
            except (ValueError, KeyError, TypeError):
                pass
        row["img"] = f"Images/{row['name']}.JPG"
        birds.append(row)
    return birds


@app.route("/gallery")
def gallery():
    birds = fetch_birds()
    return render_template("gallery.html", birds=birds)


@app.route("/")
def index():
    birds = fetch_birds()
    print(f"Number of birds: {len(birds)}")
    print(f"Number of A4 sheets: {-(-len(birds) // 9)}")  # ceiling division
    return render_template("index.html", birds=birds)


if __name__ == "__main__":
    app.run(debug=True)
