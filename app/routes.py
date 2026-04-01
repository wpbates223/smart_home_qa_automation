from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm 
from app.models import Thermostat, Alert
from app.auth import authenticate_user, create_access_token, get_current_user

router = APIRouter()

# Mock data for demonstration purposes
devices = [
    {"id": 1, "name": "Living Room Thermostat", "type": "thermostat", "status": "online"},
    {"id": 2, "name": "Front Door Camera", "type": "camera", "status": "offline"},
]

thermostat = {
    "current_temp": 70.0,
    "target_temp": 72.0,
    "mode": "cool"
}

alerts = []

# Device Endpoints
@router.get("/devices")
def get_devices(user=Depends(get_current_user)):
    return devices

# Thermostat Endpoints
@router.get("/thermostat")
def get_thermostat(user=Depends(get_current_user)):
    return thermostat

@router.post("/thermostat")
def update_thermostat(data: Thermostat):
    thermostat.update(data.dict())
    return {"message": "Thermostat updated", "data": thermostat}

# Alerts
@router.get("/alerts")
def get_alerts(user=Depends(get_current_user)):
    return alerts

@router.post("/alerts")
def create_alert(alert: Alert):
    alerts.append(alert.dict())
    return {"message": "Alert created"}

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = authenticate_user(form_data.username, form_data.password)
    
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    token = create_access_token({"sub": user["username"]})
    return {"access_token": token, "token_type": "bearer"}