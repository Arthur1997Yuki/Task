from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime

class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)

class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    done: bool | None = None

class TaskOut(BaseModel):
    id: int
    title: str
    done: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
