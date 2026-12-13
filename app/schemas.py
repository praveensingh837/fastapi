from pydantic import BaseModel, Field, ConfigDict
from typing import Literal

class IncidentCreate(BaseModel):
    title: str = Field(max_length=200)
    description: str = Field(max_length=500)
    severity: int = Field(ge=1, le=5)
    status: Literal["OPEN", "IN_PROGRESS", "CLOSED"]


class IncidentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id : int
    title: str
    description: str
    severity: int
    status: str

class IncidentUpdate(BaseModel):
    title: str | None = Field(default= None, max_length=200)
    description: str | None = Field(default=None, max_length=500)
    severity: int | None = Field(default=None, ge=1, le=5)
    status: Literal["CLOSED","IN_PROGRESS" ,"OPEN"] | None =None