import os
import sqlite3
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# ---------- DB CONNECTION ----------
def get_db_connection():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

# ---------- HOME / GALLERY ----------
@app.route("/")
def home():
    conn = get_db_connection()
    images = conn.execute(
        "SELECT * FROM images ORDER BY id DESC"
    ).fetchall()
    conn.close()
    return render_template("index.html", images=images)

# ---------- IMAGE DETAIL ----------
@app.route("/image/<int:image_id>")
def image_detail(image_id):
    conn = get_db_connection()

    image = conn.execute(
        "SELECT * FROM images WHERE id = ?",
        (image_id,)
    ).fetchone()

    tags = conn.execute("""
        SELECT tags.name FROM tags
        JOIN image_tags ON tags.id = image_tags.tag_id
        WHERE image_tags.image_id = ?
    """, (image_id,)).fetchall()

    conn.close()
    return render_template("image.html", image=image, tags=tags)

# ---------- UPLOAD ----------
@app.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        file = request.files.get("image")
        title = request.form.get("title")
        description = request.form.get("description")
        location = request.form.get("location")
        tags = request.form.get("tags")

        if not file or file.filename == "":
            return redirect(url_for("upload"))

        filename = file.filename
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        file.save(filepath)

        conn = get_db_connection()
        cursor = conn.cursor()

        # Insert image
        cursor.execute("""
            INSERT INTO images (filename, title, description, location, upload_date)
            VALUES (?, ?, ?, ?, ?)
        """, (
            filename,
            title,
            description,
            location,
            datetime.now().isoformat()
        ))

        image_id = cursor.lastrowid

        # Handle tags
        if tags:
            tag_list = [t.strip().lower() for t in tags.split(",") if t.strip()]

            for tag in tag_list:
                cursor.execute(
                    "INSERT OR IGNORE INTO tags (name) VALUES (?)",
                    (tag,)
                )

                tag_id = cursor.execute(
                    "SELECT id FROM tags WHERE name = ?",
                    (tag,)
                ).fetchone()["id"]

                cursor.execute(
                    "INSERT INTO image_tags (image_id, tag_id) VALUES (?, ?)",
                    (image_id, tag_id)
                )

        conn.commit()
        conn.close()
        return redirect(url_for("home"))

    return render_template("upload.html")

# ---------- FILTER BY TAG ----------
@app.route("/tag/<tag>")
def tag_filter(tag):
    conn = get_db_connection()
    images = conn.execute("""
        SELECT images.* FROM images
        JOIN image_tags ON images.id = image_tags.image_id
        JOIN tags ON tags.id = image_tags.tag_id
        WHERE tags.name = ?
        ORDER BY images.id DESC
    """, (tag,)).fetchall()
    conn.close()

    return render_template("index.html", images=images)

# ---------- FILTER BY LOCATION ----------
@app.route("/location/<location>")
def location_filter(location):
    conn = get_db_connection()
    images = conn.execute(
        "SELECT * FROM images WHERE location = ? ORDER BY id DESC",
        (location,)
    ).fetchall()
    conn.close()

    return render_template("index.html", images=images)

# ---------- FILTER BY DATE ----------
@app.route("/date/<date>")
def date_filter(date):
    conn = get_db_connection()
    images = conn.execute(
        "SELECT * FROM images WHERE upload_date LIKE ?",
        (date + "%",)
    ).fetchall()
    conn.close()

    return render_template("index.html", images=images)

# ---------- RUN ----------
if __name__ == "__main__":
    app.run(debug=True)
