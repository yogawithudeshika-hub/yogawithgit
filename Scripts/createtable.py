import pyodbc

db_path = r"C:\Users\balu0\Documents\Myyoga.accdb"

conn_str = (
    r"Driver={Microsoft Access Driver (*.mdb, *.accdb)};"
    rf"DBQ={db_path};"
)

conn = pyodbc.connect(conn_str)
cursor = conn.cursor()

# USERS
cursor.execute("""
CREATE TABLE Users (
    id COUNTER PRIMARY KEY,
    username TEXT(50),
    email TEXT(120),
    password_hash TEXT(128),
    created_at DATETIME
)
""")

# POSES
cursor.execute("""
CREATE TABLE Poses (
    id COUNTER PRIMARY KEY,
    name TEXT(100),
    description MEMO,
    category TEXT(50),
    difficulty TEXT(20),
    image_url TEXT(200)
)
""")

# ROUTINES
cursor.execute("""
CREATE TABLE Routines (
    id COUNTER PRIMARY KEY,
    name TEXT(100),
    description MEMO,
    level TEXT(50),
    duration INTEGER
)
""")

# ROUTINE_POSES
cursor.execute("""
CREATE TABLE RoutinePoses (
    id COUNTER PRIMARY KEY,
    routine_id INTEGER,
    pose_id INTEGER,
    pose_order INTEGER
)
""")

# FAQS
cursor.execute("""
CREATE TABLE FAQs (
    id COUNTER PRIMARY KEY,
    question MEMO,
    answer MEMO,
    embedding_vector MEMO
)
""")

conn.commit()
cursor.close()
conn.close()

print("All tables created successfully in Myyoga.accdb!")