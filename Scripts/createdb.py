import pyodbc
import os

# Path to your Access database file
db_path = r"C:\Users\balu0\Documents\Myyoga.accdb"

# Define driver and connection string
driver = "Microsoft Access Driver (*.mdb, *.accdb)"
conn_str = f"Driver={{{driver}}};DBQ={db_path};"

# Connect
conn = pyodbc.connect(conn_str)
cursor = conn.cursor()

# Test query
cursor.execute("SELECT StudentId, StudentFirstName FROM Students")  # Example table
for row in cursor.fetchall():
    print(row)

conn.close()