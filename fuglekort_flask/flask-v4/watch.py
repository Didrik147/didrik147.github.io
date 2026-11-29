from livereload import Server
from build import build

build()

server = Server()
for pattern in ("app.py", "build.py", "templates/*.html", "static/**/*.css"):
    server.watch(pattern, build)

server.serve(root="dist", port=5500, open_url_delay=1)