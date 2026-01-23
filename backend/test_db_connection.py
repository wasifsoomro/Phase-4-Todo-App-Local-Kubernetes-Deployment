import os
from sqlmodel import create_engine, SQLModel
from dotenv import load_dotenv
from sqlalchemy import text

# Load environment variables
load_dotenv()

# Get database URL from environment variable
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_app.db")
print(f"Attempting to connect to: {DATABASE_URL}")

try:
    # Create the engine
    engine = create_engine(DATABASE_URL, echo=True)

    # Test the connection
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        print("Database connection successful!")
        print(f"Result: {result.fetchone()}")

except Exception as e:
    print(f"Database connection failed: {e}")
    print("This indicates an issue with the PostgreSQL connection or credentials.")