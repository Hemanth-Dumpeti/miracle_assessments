from fastapi import FastAPI, HTTPException, status

from models import TicketCreate, TicketUpdate
from ticket_manager import TicketManager


app = FastAPI(
    title="IT Helpdesk Ticket API",
    description="REST API for managing IT helpdesk tickets",
    version="1.0.0"
)


manager = TicketManager()


# Home endpoint
@app.get("/")
def home():

    return {
        "message": "Welcome to IT Helpdesk Ticket API"
    }
# Create a new ticket
@app.post(
    "/tickets",
    status_code=status.HTTP_201_CREATED
)
def create_ticket(ticket: TicketCreate):

    ticket_data = ticket.model_dump()

    result = manager.create_ticket(ticket_data)

    if result is None:

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Ticket ID already exists"
        )

    return {
        "message": "Ticket created successfully",
        "ticket": result
    }


# Retrieve all tickets
@app.get("/tickets")
def get_all_tickets():

    return {
        "total_tickets": len(manager.get_all_tickets()),
        "tickets": manager.get_all_tickets()
    }


# Retrieve a ticket using its ID
@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: str):

    ticket = manager.get_ticket(ticket_id)

    if ticket is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found"
        )

    return ticket


# Update an existing ticket
@app.put("/tickets/{ticket_id}")
def update_ticket(ticket_id: str, update_data: TicketUpdate):

    ticket = manager.update_ticket(
        ticket_id,
        update_data.model_dump(exclude_unset=True)
    )

    if ticket is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Ticket not found"
        )

    return {
        "message": "Ticket updated successfully",
        "ticket": ticket
    }