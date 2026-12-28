from database import SessionLocal
from models import Trip, Vehicle, Driver
import random
from datetime import datetime, timedelta

db = SessionLocal()

vehicles = db.query(Vehicle).all()
drivers = db.query(Driver).all()

if not vehicles or not drivers:
    print("Сначала запустите seed.py, чтобы создать машины и водителей!")
else:
    print("Добавляем 50 рейсов...")
    for i in range(50):
        # Выбираем случайную машину и водителя
        v = random.choice(vehicles)
        d = random.choice(drivers)
        
        # Случайная дата за последние 6 месяцев
        days_ago = random.randint(1, 180)
        trip_date = datetime.now() - timedelta(days=days_ago)
        
        trip = Trip(
            vehicle_id=v.id,
            driver_id=d.id,
            route=f"Маршрут {i+1}",
            # Генерируем случайный пробег (от 50 до 500 км) и расход топлива
            # (Примечание: в вашей модели Trip пока нет полей mileage и fuel_consumed, 
            # но мы добавим их в следующем шаге, если их нет, этот скрипт может выдать ошибку)
        )
        # Если в модели есть поля, раскомментируйте:
        trip.mileage = random.randint(50, 500)
        trip.fuel_consumed = random.uniform(5.0, 50.0)
        
        db.add(trip)
    
    db.commit()
    print("50 рейсов успешно добавлены!")
db.close()