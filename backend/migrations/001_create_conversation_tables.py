"""
Migration script to create conversation and message tables for AI chatbot feature.
"""

import os
from sqlmodel import SQLModel
from models import get_engine
from models.conversation_models import Conversation, Message

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

def create_conversation_tables():
    """Create conversation and message tables."""
    print("Creating conversation and message tables...")

    # Get database engine
    engine = get_engine()

    # Create the tables
    SQLModel.metadata.create_all(engine)

    print("Conversation and message tables created successfully!")

if __name__ == "__main__":
    create_conversation_tables()