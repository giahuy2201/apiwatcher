from pydantic import BaseModel
from typing import Dict, Optional

class APIConfig(BaseModel):
    id: Optional[int] = None
    name: str
    url: str
    method: str = "GET"
    headers: Optional[Dict[str, str]] = None
    body: Optional[Dict] = None
    interval: int = 60
    fields: Optional[Dict[str, str]] = None

    class Config:
        from_attributes = True
