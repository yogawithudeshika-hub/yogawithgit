from flask import Flask, render_template, request, redirect, url_for, session, flash
import pyodbc

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Needed for session + flash messages

# Path to your Access database
DB_PATH = r"C:\Users\balu0\Documents\Myyoga.accdb"
CONN_STR = r"Driver={Microsoft Access Driver (*.mdb, *.accdb)};DBQ=" + DB_PATH + ";"

def get_connection():
    return pyodbc.connect(CONN_STR)

@app.route("/")
def home():
    if "username" in session:
        return render_template("home.html", username=session["username"])
    return render_template("home.html")

@app.route("/poses")
def poses():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT [id], [name], [category], [difficulty] FROM Poses")
    rows = cursor.fetchall()
    conn.close()
    poses_list = [{"id": r[0], "name": r[1], "category": r[2], "difficulty": r[3]} for r in rows]
    return render_template("poses.html", poses=poses_list)

@app.route("/routines")
def routines():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT [id], [name], [level], [duration] FROM Routines")
    rows = cursor.fetchall()
    conn.close()
    routines_list = [{"id": r[0], "name": r[1], "level": r[2], "duration": r[3]} for r in rows]
    return render_template("routines.html", routines=routines_list)

@app.route("/routine/<int:routine_id>")
def routine_detail(routine_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT [id], [name], [description], [level], [duration] FROM Routines WHERE [id] = ?", (routine_id,))
    routine = cursor.fetchone()

    if not routine:
        conn.close()
        return "<h2>Routine not found</h2>", 404

    routine_data = {
        "id": routine[0],
        "name": routine[1],
        "description": routine[2],
        "level": routine[3],
        "duration": routine[4],
        "poses": []
    }

    cursor.execute("""
        SELECT P.[id], P.[name], P.[category], P.[difficulty], RP.[pose_order]
        FROM RoutinePoses RP
        INNER JOIN Poses P ON RP.[pose_id] = P.[id]
        WHERE RP.[routine_id] = ?
        ORDER BY RP.[pose_order]
    """, (routine_id,))
    rows = cursor.fetchall()

    for r in rows:
        routine_data["poses"].append({
            "id": r[0],
            "name": r[1],
            "category": r[2],
            "difficulty": r[3],
            "order": r[4]
        })

    conn.close()
    return render_template("routine_detail.html", routine=routine_data)

@app.route("/faqs")
def faqs():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT [id], [question], [answer] FROM FAQs")
    rows = cursor.fetchall()
    conn.close()
    faqs_list = [{"id": r[0], "question": r[1], "answer": r[2]} for r in rows]
    return render_template("faqs.html", faqs=faqs_list)

# --- Registration Route ---
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO Users ([username], [email], [password_hash], [created_at])
            VALUES (?, ?, ?, NOW())
        """, (username, email, password))
        conn.commit()
        conn.close()

        flash("Registration successful! You can now log in.", "success")
        return redirect(url_for("home"))

    return render_template("register.html")

# --- Login Route ---
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT [username] FROM Users WHERE [email] = ? AND [password_hash] = ?", (email, password))
        user = cursor.fetchone()
        conn.close()

        if user:
            session["username"] = user[0]
            flash("Login successful! Welcome Student - @" + user[0], "success")
            return redirect(url_for("home"))
        else:
            flash("Invalid email or password. Please try again.", "error")
            return render_template("login.html")

    return render_template("login.html")

# --- Logout Route ---
@app.route("/logout")
def logout():
    session.pop("username", None)
    flash("You have logged out successfully.", "info")
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)