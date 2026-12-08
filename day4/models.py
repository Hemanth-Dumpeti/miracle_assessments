from pydantic import BaseModel, Field, ConfigDict
from typing import Literal


class TicketCreate(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    ticket_id: str = Field(
        min_length=1,
        pattern=r"^HD-\d{3,}$"
    )

    customer_name: str = Field(min_length=2)

    issue: str = Field(min_length=5)

    category: Literal[
        "Network",
        "Hardware",
        "Software",
        "Access"
    ]

    priority: Literal[
        "Low",
        "Medium",
        "High",
        "Critical"
    ] = "Medium"

    status: Literal[
        "Open",
        "In Progress",
        "Resolved",
        "Closed"
    ] = "Open"


class TicketUpdate(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    customer_name: str | None = Field(
        default=None,
        min_length=2
    )

    issue: str | None = Field(
        default=None,
        min_length=5
    )

    category: Literal[
        "Network",
        "Hardware",
        "Software",
        "Access"
    ] | None = None

    priority: Literal[
        "Low",
        "Medium",
        "High",
        "Critical"
    ] | None = None

    status: Literal[
        "Open",
        "In Progress",
        "Resolved",
        "Closed"
    ] | None = None