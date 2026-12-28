from pydantic import BaseModel

class VehicleBase(BaseModel):
    plate_number: str
    brand: str
    model: str
    year: int
    mileage: int
    status: str

class VehicleCreate(VehicleBase):
    pass

class VehicleResponse(VehicleBase):
    id: int

    class Config:
        from_attributes = True