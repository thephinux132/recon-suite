from pydantic import BaseModel, Field
from datetime import date

class Breach(BaseModel):
    """
    Represents a single data breach instance from the HIBP API.
    """
    name: str = Field(..., alias="Name", description="The name of the breach.")
    title: str = Field(..., alias="Title", description="A title for the breach.")
    domain: str = Field(..., alias="Domain", description="The domain of the breached service.")
    breach_date: date = Field(..., alias="BreachDate", description="The date the breach occurred.")
    pwn_count: int = Field(..., alias="PwnCount", description="The number of accounts affected.")
    description: str = Field(..., alias="Description", description="A description of the breach.")
    data_classes: list[str] = Field(..., alias="DataClasses", description="The types of data compromised.")
    is_verified: bool = Field(..., alias="IsVerified", description="Indicates if the breach is verified.")
