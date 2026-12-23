
import json
from pydantic import ValidationError
from schemas import TicketClassification


def classify_ticket(ticket):

    ticket = ticket.lower().strip()

    if not ticket:
        print("Invalid ticket: Description cannot be empty.")
        return None

    category = None
    urgency = "Medium"
    reason = ""

    network_keywords = [
        "wifi", "wi-fi", "internet", "network",
        "router", "connection", "connectivity"
    ]

    hardware_keywords = [
        "keyboard", "mouse", "monitor", "printer",
        "laptop screen", "battery", "broken",
        "damaged", "not starting"
    ]

    software_keywords = [
        "email", "application", "app", "software",
        "login", "password", "browser", "crashing",
        "install", "outlook"
    ]

    high_keywords = [
        "completely down", "critical", "all users",
        "cannot work", "business stopped"
    ]

    low_keywords = [
        "minor", "slightly", "occasionally",
        "cosmetic"
    ]

    if any(word in ticket for word in network_keywords):
        category = "Network"
        reason = "The ticket describes a network or connectivity issue."

    elif any(word in ticket for word in hardware_keywords):
        category = "Hardware"
        reason = "The ticket describes a physical device or hardware issue."

    elif any(word in ticket for word in software_keywords):
        category = "Software"
        reason = "The ticket describes an application or software issue."

    else:
        print("Unable to classify ticket. More information is required.")
        return None

    if any(word in ticket for word in high_keywords):
        urgency = "High"

    elif any(word in ticket for word in low_keywords):
        urgency = "Low"

    try:

        ai_response = {
            "category": category,
            "urgency": urgency,
            "reason": reason
        }

        json_output = json.dumps(ai_response)

        classification = TicketClassification.model_validate_json(
            json_output
        )

        print("\nValidated Classification:")
        print(classification.model_dump())

        return classification

    except (ValidationError, ValueError, TypeError) as error:

        print("Invalid classification:", error)
        return None
