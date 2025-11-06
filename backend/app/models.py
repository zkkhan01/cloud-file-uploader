from typing import Optional
from datetime import datetime
from sqlmodel import SQLModel, Field

class File(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    content_type: str
    url: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
