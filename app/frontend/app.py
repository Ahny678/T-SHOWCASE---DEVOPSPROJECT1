import os
import time
from flask import Flask, render_template, request, redirect, url_for, send_from_directory
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Upload folder
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Database
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# Model
class Image(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(200), nullable=False)

# Serve uploaded files
@app.route("/uploads/<filename>")
def uploaded_file(filename):
    return send_from_directory(app.config["UPLOAD_FOLDER"], filename)

# Index
@app.route("/")
def index():
    images = Image.query.all()
    return render_template("index.html", images=images)

# Upload
@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        file = request.files["image"]
        if file:
            path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
            file.save(path)
            img = Image(filename=file.filename)
            db.session.add(img)
            db.session.commit()
        return redirect(url_for("index"))
    return render_template("upload.html")

# Delete
@app.route("/delete/<int:id>")
def delete(id):
    img = Image.query.get(id)
    if img:
        os.remove(os.path.join(app.config["UPLOAD_FOLDER"], img.filename))
        db.session.delete(img)
        db.session.commit()
    return redirect(url_for("index"))

if __name__ == "__main__":
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    # Wait for DB to be ready
    while True:
        try:
            with app.app_context():
                db.create_all()
            break
        except Exception:
            print("Database not ready, retrying...")
            time.sleep(2)

    app.run(host="0.0.0.0", port=5000)