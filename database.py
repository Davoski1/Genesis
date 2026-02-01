import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

# I'm loading environment variables first. 
# If the .env file is missing, the app should crash immediately 
# rather than running with bad defaults.
load_dotenv()

# THE CONNECTION STRING
# =====================
# This adapts to my environment. 
# If I am on my laptop, it uses localhost. 
# If I am on Kaggle, I override this in the .env file.
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("❌ FATAL: DATABASE_URL is not set. I refuse to guess configurations.")

# THE ENGINE
# =====================
# I am initializing the engine with a connection pool.
# Opening a new connection for every request is expensive and unscalable.
# The pool keeps connections open and ready to work.
engine = create_engine(DATABASE_URL)

# THE SESSION FACTORY
# =====================
# This is my "SessionLocal". It’s a factory. 
# When a request comes in, I ask this factory: "Give me a workspace."
# It creates a temporary handle to the DB, does the work, and closes it.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# THE BASE MODEL
# =====================
# Every model I write will inherit from this. 
# It ensures all my tables follow the same declarative rules.
Base = declarative_base()

# DEPENDENCY INJECTION
# =====================
# I use this generator to ensure connections are ALWAYS closed.
# Even if my code errors out, the 'finally' block runs.
# No memory leaks allowed in this codebase.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()