from sqlalchemy import create_engine

# Using SQLite for a quick test
engine = create_engine("sqlite:///yoga.db")
print("SQLAlchemy connected to:", engine)