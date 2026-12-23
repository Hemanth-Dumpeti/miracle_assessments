
from pydantic import BaseModel
from typing import Literal


class TicketClassification(BaseModel):

    category: Literal[
        "Network",
        "Hardware",
        "Software"
    ]

    urgency: Literal[
        "Low",
        "Medium",
        "High"
    ]

    reason: str
