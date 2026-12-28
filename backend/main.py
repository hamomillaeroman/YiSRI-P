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

from datetime import date as date_type
from fastapi import Query
from sqlalchemy import func

@app.get("/api/analytics/summary")
def get_analytics_summary(
    date_from: date_type = Query(...),
    date_to: date_type = Query(...),
    vehicle_id: int | None = Query(None),
    db: Session = Depends(get_db),
):
    # 1. Показатели
    stmt = (
        db.query(
            func.coalesce(func.sum(models.Trip.mileage), 0),
            func.coalesce(func.sum(models.Trip.fuel_consumed), 0),
        )
        .filter(models.Trip.trip_date >= date_from)
        .filter(models.Trip.trip_date <= date_to)
    )
    if vehicle_id is not None:
        stmt = stmt.filter(models.Trip.vehicle_id == vehicle_id)

    total_mileage, total_fuel = stmt.one()
    total_mileage = float(total_mileage or 0)
    total_fuel = float(total_fuel or 0)
    avg_100 = round(total_fuel / total_mileage * 100, 2) if total_mileage > 0 else 0.0

    # Просроченные / незавершённые ТО за период
    overdue_q = db.query(func.count(models.Maintenance.id)).filter(
        models.Maintenance.planned_date >= date_from,
        models.Maintenance.planned_date <= date_to,
        models.Maintenance.status != "выполнено",
    )
    if vehicle_id is not None:
        overdue_q = overdue_q.filter(models.Maintenance.vehicle_id == vehicle_id)
    overdue = int(overdue_q.scalar() or 0)

    # 2. Диаграмма по месяцам (линейная)
    month_expr = func.date_trunc("month", models.Trip.trip_date)
    q_month = (
        db.query(
            month_expr.label("month"),
            func.coalesce(func.sum(models.Trip.mileage), 0).label("mileage"),
            func.coalesce(func.sum(models.Trip.fuel_consumed), 0).label("fuel"),
        )
        .filter(models.Trip.trip_date >= date_from)
        .filter(models.Trip.trip_date <= date_to)
        .group_by(month_expr)
        .order_by(month_expr)
    )
    if vehicle_id is not None:
        q_month = q_month.filter(models.Trip.vehicle_id == vehicle_id)
    by_month = [
        {"month": r.month.date().isoformat(), "mileage": int(r.mileage or 0), "fuel": float(r.fuel or 0)}
        for r in q_month.all() if r.month is not None
    ]

    # 3. Диаграмма по автомобилям (столбчатая)
    label_expr = func.concat(models.Vehicle.plate_number, " ", models.Vehicle.brand)
    q_vehicle = (
        db.query(
            label_expr.label("label"),
            func.coalesce(func.sum(models.Trip.mileage), 0).label("mileage"),
            func.coalesce(func.sum(models.Trip.fuel_consumed), 0).label("fuel"),
        )
        .join(models.Vehicle, models.Vehicle.id == models.Trip.vehicle_id)
        .filter(models.Trip.trip_date >= date_from)
        .filter(models.Trip.trip_date <= date_to)
        .group_by(models.Vehicle.id, models.Vehicle.plate_number, models.Vehicle.brand)
        .order_by(func.sum(models.Trip.mileage).desc())
    )
    if vehicle_id is not None:
        q_vehicle = q_vehicle.filter(models.Trip.vehicle_id == vehicle_id)
    by_vehicle = [
        {"label": r.label, "mileage": int(r.mileage or 0), "fuel": float(r.fuel or 0)}
        for r in q_vehicle.all()
    ]

    # 4. Топ-5 по расходу + Остальные (кольцевая)
    top_consumers = [{"label": r["label"], "value": round(r["fuel"], 2)} for r in by_vehicle[:5]]
    if len(by_vehicle) > 5:
        rest = sum(r["fuel"] for r in by_vehicle[5:])
        top_consumers.append({"label": "Остальные", "value": round(rest, 2)})

    return {
        "filters": {
            "date_from": date_from.isoformat(),
            "date_to": date_to.isoformat(),
            "vehicle_id": vehicle_id,
        },
        "indicators": {
            "total_mileage": total_mileage,
            "total_fuel": total_fuel,
            "avg_consumption_per_100km": avg_100,
            "overdue_maintenance": overdue,
        },
        "charts": {
            "mileage_by_month": by_month,
            "by_vehicle": by_vehicle,
            "top_consumers": top_consumers,
        },
    }
from documents import router as documents_router
app.include_router(documents_router)

@app.get("/api/trips")
def get_trips(db: Session = Depends(get_db)):
    trips = db.query(models.Trip).order_by(models.Trip.id.desc()).all()
    return [
        {
            "id": t.id,
            "vehicle_id": t.vehicle_id,
            "driver_id": t.driver_id,
            "route": t.route,
            "mileage": t.mileage,
            "fuel_consumed": t.fuel_consumed,
            "trip_date": t.trip_date.isoformat() if getattr(t, "trip_date", None) else None,
        }
        for t in trips
    ]