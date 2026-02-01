from enum import Enum
from pydantic import BaseModel, Field
from typing import Optional

# fixed values for status field
class TodoStatus(str, Enum):
    started = "started"
    in_progress = "in_progress"
    completed = "completed"

class TodoCreate(BaseModel):
    title: str = Field(min_length=10, max_length=100)
    # by default every todo has a started status 
    # status: TodoStatus = TodoStatus.started

class TodoUpdate(BaseModel):
    title: Optional[str] = Field(default=None, max_length=100)
    status: Optional[TodoStatus] = None

class TodoOut(BaseModel):
    id: str
    title: str
    status: TodoStatus