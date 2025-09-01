from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Dict

router = APIRouter()

class EndpointConfig(BaseModel):
    name: str
    url: str
    method: str
    headers: Dict[str, str]
    body: Dict[str, str]

class DriftDetectionResult(BaseModel):
    endpoint: str
    drifted: bool
    details: str

@router.post("/baseline-configurations", response_model=List[EndpointConfig])
async def upload_baseline_configurations(configs: List[EndpointConfig]):
    # Logic to save baseline configurations
    return configs

@router.post("/current-configurations", response_model=List[EndpointConfig])
async def upload_current_configurations(configs: List[EndpointConfig]):
    # Logic to save current configurations
    return configs

@router.get("/drift-detection", response_model=List[DriftDetectionResult])
async def detect_drift():
    # Logic to compare baseline and current configurations
    return []  # Return drift detection results as a list of DriftDetectionResult