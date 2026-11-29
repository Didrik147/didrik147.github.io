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

EXCLUDED_BIRDS = {"Lomvi", "Gravand"}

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
  return birds

@app.route("/")
def index():
  birds = fetch_birds()[0:9*3]
  print(f"Number of birds: {len(birds)}")
  print(f"Number of A4 sheets: {-(-len(birds) // 9)}")  # ceiling division
  return render_template("index.html", birds=birds)


if __name__ == "__main__":
  app.run(debug=True)
   
  """ 
  server = Server(app.wsgi_app)
  server.watch('**/*.py')
  server.watch('templates/*.html')
  server.watch('templates/**/*.html')
  server.watch('static/**/*.css')
  server.watch('static/**/*.js')
  
  server.serve(port=5000, debug=True) 
  """