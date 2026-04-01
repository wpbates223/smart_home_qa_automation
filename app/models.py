from pydantic import BaseModel

class Device(BaseModel):
    id: int
    name: str
    type: str
    status: str

class Thermostat(BaseModel):
    current_temp: float
    target_temp: float
    mode: str

class Alert(BaseModel):
    id: int
    message: str
    severity: str