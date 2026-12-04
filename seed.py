from database import SessionLocal
from models import Vehicle, Driver, Trip
import random
from datetime import datetime, timedelta

db = SessionLocal()

# 1. Добавляем машины (30 штук)
brands = [
    ("Toyota", "Camry"), ("Kia", "Rio"), ("Ford", "Focus"), 
    ("Volkswagen", "Polo"), ("Skoda", "Octavia"), ("Nissan", "Qashqai"),
    ("Hyundai", "Solaris"), ("Renault", "Logan"), ("Mazda", "6"), ("Lada", "Vesta")
]

print("Добавляем 30 машин...")
for i in range(30):
    brand, model = random.choice(brands)
    car = Vehicle(
        plate_number=f"А{i+100}ВС77",
        brand=brand,
        model=model,
        year=random.randint(2015, 2023),
        mileage=random.randint(10000, 300000),
        status=random.choice(["в эксплуатации", "в эксплуатации", "на ТО", "списан"])
    )
    db.add(car)

# 2. Добавляем водителей (10 штук)
print("Добавляем водителей...")
names = ["Иванов", "Петров", "Сидоров", "Смирнов", "Кузнецов", "Попов", "Васильев", "Соколов", "Михайлов", "Новиков"]
for i, name in enumerate(names):
    driver = Driver(
        last_name=name,
        first_name="Иван",
        license_number=f"99AA{i:06d}"
    )
    db.add(driver)

db.commit() # Сохраняем в базу
print("Данные успешно добавлены!")
db.close()