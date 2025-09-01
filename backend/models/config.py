from pydantic import BaseModel
from typing import List, Optional

class EndpointConfig(BaseModel):
    name: str
    url: str
    method: str
    headers: Optional[dict] = None
    body: Optional[dict] = None

class BaselineConfig(BaseModel):
    endpoints: List[EndpointConfig]

class CurrentConfig(BaseModel):
    endpoints: List[EndpointConfig]