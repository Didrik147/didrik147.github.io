from flask import Flask, render_template
import os

app = Flask(__name__)

@app.route("/")
def gallery():
    image_folder = os.path.join(app.static_folder, "images")
    images = os.listdir(image_folder)
    return render_template("gallery.html", images=images)

if __name__ == "__main__":
    app.run(debug=True)