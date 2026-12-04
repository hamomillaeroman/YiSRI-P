from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
from database import SessionLocal, engine
import models, schemas
# Создаем приложение
app = FastAPI(title="Автопарк API")
# Разрешаем запросы с нашего сайта (Vue)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Функция для получения сессии базы данных
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
@app.get("/")
def read_root():
    return {"message": "Сервер Автопарка работает!"}
# Эндпоинт для получения списка всех автомобилей
@app.get("/api/vehicles", response_model=List[schemas.VehicleResponse])
def get_vehicles(db: Session = Depends(get_db)):
    vehicles = db.query(models.Vehicle).all()
    return vehicles
# Эндпоинт для создания автомобиля (с проверкой на дубликат)
@app.post("/api/vehicles", response_model=schemas.VehicleResponse)
def create_vehicle(vehicle: schemas.VehicleCreate, db: Session = Depends(get_db)):
    # Проверяем, есть ли уже машина с таким номером
    existing_vehicle = db.query(models.Vehicle).filter(models.Vehicle.plate_number == vehicle.plate_number).first()
    if existing_vehicle:
        raise HTTPException(status_code=400, detail="Автомобиль с таким госномером уже существует в базе")
    db_vehicle = models.Vehicle(
        plate_number=vehicle.plate_number,
        brand=vehicle.brand,
        model=vehicle.model,
        year=vehicle.year,
        mileage=vehicle.mileage,
        status=vehicle.status
    )
    db.add(db_vehicle)
    db.commit()
    db.refresh(db_vehicle)
    return db_vehicle

from sqlalchemy import func

@app.get("/api/analytics/summary")
def get_analytics(db: Session = Depends(get_db)):
    # 1. Суммарный пробег (сумма всех mileage в рейсах)
    total_mileage = db.query(func.sum(models.Trip.mileage)).scalar() or 0
    # 2. Суммарный расход топлива
    total_fuel = db.query(func.sum(models.Trip.fuel_consumed)).scalar() or 0.0
    # 3. Количество автомобилей в базе
    total_vehicles = db.query(models.Vehicle).count()

    return {
        "total_mileage": round(float(total_mileage), 2),
        "total_fuel": round(float(total_fuel), 2),
        "total_vehicles": total_vehicles
    }