import pytest

from fastapi.testclient import TestClient

from api import app, manager


client = TestClient(app)


# Reset sample data before every test
@pytest.fixture(autouse=True)
def reset_tickets():

    manager.tickets = [
        {
            "ticket_id": "HD-001",
            "customer_name": "Emily Carter",
            "issue": "Wi-Fi not connecting",
            "category": "Network",
            "priority": "High",
            "status": "Open"
        },
        {
            "ticket_id": "HD-002",
            "customer_name": "John Smith",
            "issue": "Laptop not starting",
            "category": "Hardware",
            "priority": "Critical",
            "status": "In Progress"
        }
    ]


# Test home endpoint
def test_home():

    response = client.get("/")

    assert response.status_code == 200

    assert response.json()["message"] == "Welcome to IT Helpdesk Ticket API"


# Test creating a ticket
def test_create_ticket():

    ticket = {
        "ticket_id": "HD-003",
        "customer_name": "David Miller",
        "issue": "Printer not working",
        "category": "Hardware",
        "priority": "Medium",
        "status": "Open"
    }

    response = client.post("/tickets", json=ticket)

    assert response.status_code == 201

    assert response.json()["ticket"]["ticket_id"] == "HD-003"


# Test duplicate ticket
def test_duplicate_ticket():

    ticket = {
        "ticket_id": "HD-001",
        "customer_name": "Emily Carter",
        "issue": "Wi-Fi not connecting",
        "category": "Network"
    }

    response = client.post("/tickets", json=ticket)

    assert response.status_code == 409


# Test missing required fields
def test_missing_fields():

    ticket = {
        "ticket_id": "HD-004",
        "customer_name": "David Miller"
    }

    response = client.post("/tickets", json=ticket)

    assert response.status_code == 422


# Test invalid ticket ID format
def test_invalid_ticket_id():

    ticket = {
        "ticket_id": "TICKET-001",
        "customer_name": "David Miller",
        "issue": "Printer not working",
        "category": "Hardware"
    }

    response = client.post("/tickets", json=ticket)

    assert response.status_code == 422


# Test invalid category
def test_invalid_category():

    ticket = {
        "ticket_id": "HD-004",
        "customer_name": "David Miller",
        "issue": "Printer not working",
        "category": "Electricity"
    }

    response = client.post("/tickets", json=ticket)

    assert response.status_code == 422


# Test retrieving all tickets
def test_get_all_tickets():

    response = client.get("/tickets")

    assert response.status_code == 200

    assert response.json()["total_tickets"] == 2


# Test retrieving an existing ticket
def test_get_ticket():

    response = client.get("/tickets/HD-001")

    assert response.status_code == 200

    assert response.json()["customer_name"] == "Emily Carter"


# Test retrieving an unknown ticket
def test_ticket_not_found():

    response = client.get("/tickets/HD-999")

    assert response.status_code == 404


# Test updating a ticket
def test_update_ticket():

    update_data = {
        "status": "Resolved",
        "priority": "Low"
    }

    response = client.put(
        "/tickets/HD-001",
        json=update_data
    )

    assert response.status_code == 200

    assert response.json()["ticket"]["status"] == "Resolved"


# Test updating an unknown ticket
def test_update_unknown_ticket():

    update_data = {
        "status": "Resolved"
    }

    response = client.put(
        "/tickets/HD-999",
        json=update_data
    )

    assert response.status_code == 404


# Test invalid update status
def test_invalid_update_status():

    update_data = {
        "status": "Pending"
    }

    response = client.put(
        "/tickets/HD-001",
        json=update_data
    )

    assert response.status_code == 422


# Test updating with an empty body
def test_empty_update():

    response = client.put(
        "/tickets/HD-001",
        json={}
    )

    assert response.status_code == 200