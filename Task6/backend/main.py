from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload
from sqlalchemy.exc import IntegrityError
from backend.database import engine, Base, get_db
from backend.models import Ticket, Category
from fastapi.middleware.cors import CORSMiddleware
from backend.schemas import (
    TicketCreate,
    TicketUpdate,
    TicketResponse,
    CategoryCreate
)
app = FastAPI(title="Ticket Management API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Create tables automatically
Base.metadata.create_all(bind=engine)
# Insert default categories
default_categories = ["Network", "Software", "Hardware"]
db = next(get_db())
try:
    for name in default_categories:
        existing = db.query(Category).filter(
            Category.category_name == name
        ).first()
        if not existing:
            db.add(Category(category_name=name))
    db.commit()
finally:
    db.close()
# CREATE TICKET
@app.post("/tickets", response_model=TicketResponse)
def create_ticket(
    data: TicketCreate,
    db: Session = Depends(get_db)
):
    # Check whether category exists
    category = db.query(Category).filter(
    Category.category_name == data.category_name
).first()
    if not category:
        raise HTTPException(
            status_code=404,
            detail="Category not found. Create category first."
        )
    # Create ticket
    ticket = Ticket(
        ticket_id=data.ticket_id,
        customer_name=data.customer_name,
        issue=data.issue,
        status=data.status,
        category_id=category.id
    )
    db.add(ticket)
    try:
        db.commit()
        db.refresh(ticket)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Ticket ID already exists"
        )
    return {
        "id": ticket.id,
        "ticket_id": ticket.ticket_id,
        "customer_name": ticket.customer_name,
        "issue": ticket.issue,
        "status": ticket.status,
        "category_name": category.category_name
    }
# READ ALL TICKETS
@app.get("/")
def home():
    return {
        "message": "Ticket Management API is running!"
    }
@app.get("/tickets")
def get_tickets(db: Session = Depends(get_db)):

    tickets = db.query(Ticket).options(
        joinedload(Ticket.category)
    ).all()
    return [
        {
            "ticket_id": t.ticket_id,
            "customer_name": t.customer_name,
            "issue": t.issue,
            "category": t.category.category_name,
            "status": t.status
        }
        for t in tickets
    ]
# READ SINGLE TICKET
@app.get("/tickets/{ticket_id}")
def get_ticket(
    ticket_id: str,
    db: Session = Depends(get_db)
):
    ticket = db.query(Ticket).filter(
        Ticket.ticket_id == ticket_id
    ).first()
    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )
    return ticket
# UPDATE TICKET
@app.put("/tickets/{ticket_id}")
def update_ticket(
    ticket_id: str,
    data: TicketUpdate,
    db: Session = Depends(get_db)
):
    ticket = db.query(Ticket).filter(
        Ticket.ticket_id == ticket_id
    ).first()
    if not ticket:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )
    updates = data.model_dump(exclude_unset=True)
    for key, value in updates.items():
        setattr(ticket, key, value)
    db.commit()
    db.refresh(ticket)
    return {
        "message": "Ticket updated successfully",
        "ticket_id": ticket.ticket_id,
        "status": ticket.status
    }
# FILTER BY CATEGORY
@app.get("/tickets/filter/category/{category_name}")
def filter_by_category(
    category_name: str,
    db: Session = Depends(get_db)
):
    tickets = db.query(Ticket).join(Category).filter(
        Category.category_name == category_name
    ).all()
    return tickets
# FILTER BY STATUS
@app.get("/tickets/filter/status/{status}")
def filter_by_status(
    status: str,
    db: Session = Depends(get_db)
):
    tickets = db.query(Ticket).filter(
        Ticket.status == status
    ).all()
    return tickets
