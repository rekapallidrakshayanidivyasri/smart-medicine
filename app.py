from flask import Flask, render_template, request, redirect, url_for, jsonify
import sqlite3
import time
import threading

app = Flask(__name__)

# ---------- Database Setup ----------
def connect_db():
    conn = sqlite3.connect("medicines.db", check_same_thread=False)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS medicines (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            time TEXT
        )
    """)
    conn.commit()
    return conn 

conn = connect_db()

# ---------- Routes ----------
@app.route("/")
def home():
    cur = conn.cursor()
    cur.execute("SELECT * FROM medicines")
    medicines = cur.fetchall()
    return render_template("index.html", medicines=medicines)

@app.route("/add", methods=["POST"])
def add_medicine():
    name = request.form["name"]
    med_time = request.form["time"]
    cur = conn.cursor()
    cur.execute("INSERT INTO medicines (name, time) VALUES (?, ?)", (name, med_time))
    conn.commit()
    return redirect(url_for("home"))

@app.route("/delete/<int:id>")
def delete_medicine(id):
    cur = conn.cursor()
    cur.execute("DELETE FROM medicines WHERE id=?", (id,))
    conn.commit()
    return redirect(url_for("home"))

# API for JS reminders
@app.route("/api/medicines")
def api_medicines():
    cur = conn.cursor()
    cur.execute("SELECT * FROM medicines")
    medicines = cur.fetchall()
    return jsonify(medicines)

if __name__ == "__main__":
    app.run(debug=True)