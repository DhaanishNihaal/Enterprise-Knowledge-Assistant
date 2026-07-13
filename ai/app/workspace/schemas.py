from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class WorkspaceCreate(BaseModel):
    name: str

class WorkspaceUpdate(BaseModel):
    name: str

class WorkspaceResponse(BaseModel):
    id: str
    owner_id: str
    name: str
    created_at: datetime
    updated_at: datetime
