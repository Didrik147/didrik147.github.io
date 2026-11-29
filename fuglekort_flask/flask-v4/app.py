from flask import Flask, render_template
from livereload import Server
import csv
import requests
import io

app = Flask(__name__)

SPREADSHEET_URL = (
  "https://docs.google.com/spreadsheets/d/e/"
  "2PACX-1vTNeV8IOdFb29xK4JS0tvnTk4uijz0DQ80XOqRqyaonYOzhhUdxmUApJwHjePNk9GCfA8MKSI78g79H"
  "/pub?gid=310952346&single=true&output=csv"
)

EXCLUDED_BIRDS = {}

def sort_key(bird):
  def norsk(s):
    # Norsk alfabetisk rekkefølge: æ < ø < å, etter z
    return (s or "").casefold().translate(str.maketrans("æøå", "{|}"))
  return (norsk(bird.get("color")), norsk(bird.get("name")))


def fetch_birds():
  response = requests.get(SPREADSHEET_URL)
  response.encoding = "utf-8"
  reader = csv.DictReader(io.StringIO(response.text))
  birds = []
  for row in reader:
    if row.get("name") in EXCLUDED_BIRDS:
      continue
    # Coerce numeric-looking fields
    for field in ("cost", "power", "points"):
      try:
          row[field] = int(row[field])
      except (ValueError, KeyError, TypeError):
          pass

    birds.append(row)

  birds.sort(key=sort_key)
  return birds


# Forslag: 15 fra hvert habitat. 15*3 = 45 kort
# Dette gir 45/9 = 5 A4-ark.
# Må lage starting-kort (grå?) og noen tilsvarende silver/fire gem
# Må sjekke fordeling av effekter i habitat (kan være nødvendig å omfordele)
# Kan også lage kort som ikke har noen spesifikk effekt, men mye poeng i forhold til kostnad.
# Pass på effekt passer kortet (mat, flokk etc.)
@app.route("/")
def index():
  birds = fetch_birds()
  #print(f"Number of birds: {len(birds)}")
  #print(f"Number of A4 sheets: {-(-len(birds) // 9)}")  # ceiling division
  return render_template("index.html", birds=birds)


if __name__ == "__main__":
  #app.run(debug=True)
  server = Server(app.wsgi_app)
  server.watch('*.py')
  server.watch('templates/*.html')
  server.watch('static/**/*.css')
  
  server.serve(port=5000, debug=True) 