from flask import Flask, jsonify, render_template
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("data.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/api/v1/counts")
def counts():
    db = get_db()
    count = db.execute("SELECT COUNT(*) FROM organizations").fetchone()[0]
    return jsonify({"orgs_count": count})

@app.route("/api/v1/org/<int:org_id>")
def org(org_id):
    db = get_db()
    row = db.execute("SELECT * FROM organizations WHERE id = ?", (org_id,)).fetchone()
    if row is None:
        return jsonify({"error": "not found"}), 404
    return jsonify(dict(row))

@app.route("/banner/<int:org_id>")
def banner(org_id):
    db = get_db()
    row = db.execute("SELECT old_uuid FROM organizations WHERE id = ?", (org_id,)).fetchone()
    if row is None:
        return "Not found", 404
    return render_template("banner.html", old_uuid=row["old_uuid"])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)