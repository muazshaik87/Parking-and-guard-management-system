from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class VehicleEntryRequest(BaseModel):
    plate_number: str
    entry_snapshot_url: Optional[str] = None

class VehicleExitRequest(BaseModel):
    plate_number: str
    exit_snapshot_url: Optional[str] = None

class GuardActivityRequest(BaseModel):
    guard_name: str
    activity_type: str
    status: str = "active"
    location: Optional[str] = None
    snapshot_url: Optional[str] = None
    notes: Optional[str] = None

class AlertRequest(BaseModel):
    alert_type: str
    severity: str
    message: str
    metadata: Optional[dict] = None

class ResolveAlertRequest(BaseModel):
    alert_id: str
    resolved_by: str

class DetectionResult(BaseModel):
    plate_number: Optional[str]
    confidence: float
    bbox: Optional[tuple]
    timestamp: datetime

class GuardPresenceRequest(BaseModel):
    guard_name: str
    location: str = "main_gate"
