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
    category_name: Literal["Network", "Software", "Hardware"]
    status: Literal["Open", "In Progress", "Closed"] = "Open"
class TicketUpdate(BaseModel):
    customer_name: str | None = None
    issue: str | None = None
    status: Literal["Open", "In Progress", "Closed"] 
class TicketResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    ticket_id: str
    customer_name: str
    issue: str
    status: str
    category_name: str
class CategoryCreate(BaseModel):
    category_name: Literal["Network", "Software", "Hardware"]
