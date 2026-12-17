from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from backend.database import Base
# Category table
class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    category_name = Column(String(50), unique=True, nullable=False)

    # One category can have many tickets
    tickets = relationship("Ticket", back_populates="category")
# Ticket table
class Ticket(Base):
    __tablename__ = "tickets"
    id = Column(Integer, primary_key=True, index=True)
    ticket_id = Column(String(20), unique=True, nullable=False)
    customer_name = Column(String(100), nullable=False)
    issue = Column(String(255), nullable=False)
    status = Column(String(20), default="Open")
    # Foreign key
    category_id = Column(
        Integer,
        ForeignKey("categories.id"),
        nullable=False
    )
    # Relationship
    category = relationship("Category", back_populates="tickets")
