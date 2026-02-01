from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from database import Base

# USER MODEL
# =====================
# This is the foundation of the identity system.
# I am defining explicit constraints (nullable=False, unique=True).
# The database enforces data integrity, not just the frontend.
class User(Base):
    __tablename__ = "users"

    # Primary Key: The immutable identifier.
    id = Column(Integer, primary_key=True, index=True)
    
    # Email: Must be unique. Indexed for fast lookups during login.
    email = Column(String, unique=True, index=True, nullable=False)
    
    # Password: I store the HASH, never the plain text. 
    # Security is not an afterthought.
    hashed_password = Column(String, nullable=False)
    
    # State: A flag to soft-delete or ban users without losing data.
    is_active = Column(Boolean, default=True)
    
    # Audit: I need to know when this record was born.
    # 'server_default' ensures the DB handles the timestamp, not the Python script.
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    def __repr__(self):
        # A clean string representation for debugging logs.
        return f"<User(email={self.email}, active={self.is_active})>"