from flask import Flask, jsonify
import pyodbc

app = Flask(__name__)

# Path to your Access database
DB_PATH = r"C:\Users\balu0\Documents\Myyoga.accdb"
CONN_STR = r"Driver={Microsoft Access Driver (*.mdb, *.accdb)};DBQ=" + DB_PATH + ";"

def get_connection():
    return pyodbc.connect(CONN_STR)

@app.route("/")
def home():
    return "<h1>Welcome to MyYoga WebApp</h1><p>Use /poses, /routines, /faqs, or /routine/&lt;id&gt; to view data.</p>"

@app.route("/poses")
def poses():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT [id], [name], [category], [difficulty] FROM Poses")
    rows = cursor.fetchall()
    conn.close()
    poses_list = [{"id": r[0], "name": r[1], "category": r[2], "difficulty": r[3]} for r in rows]
    return jsonify(poses_list)

@app.route("/routines")
def routines():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT [id], [name], [level], [duration] FROM Routines")
    rows = cursor.fetchall()
    conn.close()
    routines_list = [{"id": r[0], "name": r[1], "level": r[2], "duration": r[3]} for r in rows]
    return jsonify(routines_list)

@app.route("/faqs")
def faqs():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT [id], [question], [answer] FROM FAQs")
    rows = cursor.fetchall()
    conn.close()
    faqs_list = [{"id": r[0], "question": r[1], "answer": r[2]} for r in rows]
    return jsonify(faqs_list)

# --- NEW ROUTE: Routine detail with linked poses ---
@app.route("/routine/<int:routine_id>")
def routine_detail(routine_id):
    conn = get_connection()
    cursor = conn.cursor()

    # Get routine info
    cursor.execute("SELECT [id], [name], [description], [level], [duration] FROM Routines WHERE [id] = ?", (routine_id,))
    routine = cursor.fetchone()

    if not routine:
        conn.close()
        return jsonify({"error": "Routine not found"}), 404

    routine_data = {
        "id": routine[0],
        "name": routine[1],
        "description": routine[2],
        "level": routine[3],
        "duration": routine[4],
        "poses": []
    }

    # Get linked poses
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
    return jsonify(routine_data)

if __name__ == "__main__":
    app.run(debug=True)