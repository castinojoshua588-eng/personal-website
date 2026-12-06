"""Joshua Jay Castino — Personal Portfolio (Flask).

Run:  python app.py   ->  http://127.0.0.1:5000
"""
import os
import sqlite3

from flask import Flask, jsonify, render_template, request

from data import ACHIEVEMENTS, GALLERY, PROJECTS, SKILLS, TECH_STACK

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "messages.db")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS messages (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   name TEXT NOT NULL,
                   email TEXT NOT NULL,
                   message TEXT NOT NULL,
                   created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
               )"""
        )


@app.route("/")
def index():
    return render_template(
        "index.html",
        # Only published projects are listed (see the rule in data.py).
        projects=[p for p in PROJECTS if p.get("published")],
        tech_stack=TECH_STACK,
        skills=SKILLS,
        achievements=ACHIEVEMENTS,
        gallery=GALLERY,
    )


@app.route("/project/<slug>")
def project_detail(slug):
    project = next((p for p in PROJECTS if p["slug"] == slug and p.get("published")), None)
    if project is None:
        return jsonify({"error": "Project not found"}), 404
    return jsonify(project)


@app.route("/contact", methods=["POST"])
def contact():
    data = request.get_json(silent=True) or request.form
    name = (data.get("name") or "").strip()
    email = (data.get("email") or "").strip()
    message = (data.get("message") or "").strip()
    if not name or not email or not message:
        return jsonify({"ok": False, "error": "Please fill in name, email and message."}), 400
    init_db()
    with get_db() as conn:
        conn.execute(
            "INSERT INTO messages (name, email, message) VALUES (?, ?, ?)",
            (name, email, message),
        )
    return jsonify({"ok": True, "message": "Thank you! Your message has been received."})


@app.route("/robots.txt")
def robots():
    """Tells search engines they may index the whole site, and where the sitemap is."""
    body = "User-agent: *\nAllow: /\nSitemap: " + request.host_url.rstrip("/") + "/sitemap.xml\n"
    return app.response_class(body, mimetype="text/plain")


@app.route("/sitemap.xml")
def sitemap():
    """Sitemap so Google can find every public page. URLs are built from the
    live domain, so this works on Render or any host without code changes."""
    base = request.host_url.rstrip("/")
    body = '<?xml version="1.0" encoding="UTF-8"?>' \
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' \
        f"<url><loc>{base}/</loc></url>" \
        "</urlset>"
    return app.response_class(body, mimetype="application/xml")


@app.route("/messages")
def messages():
    """Contact-message inbox — DISABLED before public deploy: this page has
    no login, so leaving it on would let anyone on the internet read every
    message sent through the contact form (names, emails, contents).
    Messages are still saved in messages.db by /contact; read them by
    downloading that file from the host. Re-enable only behind a login."""
    return jsonify({"error": "Not found"}), 404


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
