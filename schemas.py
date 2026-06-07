from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime

class IncidentBase(BaseModel):
    title: str
    description: str
    severity: str
    source_log: str

class IncidentCreate(IncidentBase):
    pass

class IncidentResponse(IncidentBase):
    id: int
    incident_id: str
    status: str
    root_cause: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

class HealthResponse(BaseModel):
    status: str
    agents: List[str] = ["Monitoring", "Diagnosis", "Fix", "Deployment"]