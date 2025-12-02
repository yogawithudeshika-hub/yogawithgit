import pyodbc

db_path = r"C:\Users\balu0\Documents\Myyoga.accdb"
conn_str = r"Driver={Microsoft Access Driver (*.mdb, *.accdb)};DBQ=" + db_path + ";"

conn = pyodbc.connect(conn_str)
cursor = conn.cursor()

# --- Insert sample poses ---
poses = [
    ("Downward Dog", "A foundational yoga pose that stretches the entire body.", "Stretch", "Beginner", "downward_dog.jpg"),
    ("Tree Pose", "A balancing pose that strengthens legs and improves focus.", "Balance", "Beginner", "tree_pose.jpg"),
    ("Warrior II", "A standing pose that builds strength and stamina.", "Strength", "Intermediate", "warrior2.jpg")
]

for name, desc, category, difficulty, img in poses:
    cursor.execute("""
        INSERT INTO Poses ([name], [description], [category], [difficulty], [image_url])
        VALUES (?, ?, ?, ?, ?)
    """, (name, desc, category, difficulty, img))

conn.commit()

print("Poses inserted:")
cursor.execute("SELECT [id], [name], [category], [difficulty] FROM Poses")
for row in cursor.fetchall():
    print(row)

# --- Insert a sample routine ---
cursor.execute("""
    INSERT INTO Routines ([name], [description], [level], [duration])
    VALUES (?, ?, ?, ?)
""", ("Beginner Morning Flow", "A short routine to energize your morning.", "Beginner", 15))

conn.commit()

cursor.execute("SELECT @@IDENTITY")
routine_id = cursor.fetchone()[0]
print(f"\nRoutine inserted with ID {routine_id}")

cursor.execute("SELECT [id], [name], [level], [duration] FROM Routines")
print("Routines:")
for row in cursor.fetchall():
    print(row)

# --- Link poses to routine ---
cursor.execute("SELECT [id] FROM Poses")
pose_ids = [row[0] for row in cursor.fetchall()]

order = 1
for pid in pose_ids:
    cursor.execute("""
        INSERT INTO RoutinePoses ([routine_id], [pose_id], [pose_order])
        VALUES (?, ?, ?)
    """, (routine_id, pid, order))
    order += 1

conn.commit()

print("\nRoutinePoses linked:")
cursor.execute("SELECT [routine_id], [pose_id], [pose_order] FROM RoutinePoses")
for row in cursor.fetchall():
    print(row)

# --- Insert sample FAQs ---
faqs = [
    ("What is yoga?", "Yoga is a practice that combines physical postures, breathing techniques, and meditation."),
    ("How often should I practice?", "Beginners can start with 2-3 sessions per week and gradually increase."),
]

for q, a in faqs:
    cursor.execute("""
        INSERT INTO FAQs ([question], [answer])
        VALUES (?, ?)
    """, (q, a))

conn.commit()

print("\nFAQs inserted:")
cursor.execute("SELECT [id], [question] FROM FAQs")
for row in cursor.fetchall():
    print(row)

cursor.close()
conn.close()

print("\n✅ Sample data inserted and verified in Myyoga.accdb!")