import random
from datetime import date, timedelta
from sqlalchemy import text
from database import engine
import models

def main():
    table = models.Trip.__table__.name
    with engine.begin() as conn:
        # Добавить колонку, если её нет
        conn.execute(text(f'ALTER TABLE {table} ADD COLUMN IF NOT EXISTS trip_date DATE'))

        # Заполнить пустые даты в диапазоне 2025 года
        rows = conn.execute(text(f'SELECT id FROM {table} WHERE trip_date IS NULL')).fetchall()
        start = date(2025, 1, 10)
        for (trip_id,) in rows:
            d = start + timedelta(days=random.randint(0, 330))
            conn.execute(
                text(f'UPDATE {table} SET trip_date = :d WHERE id = :id'),
                {"d": d, "id": trip_id},
            )
    print(f"Готово: обновлено {len(rows)} рейсов")

if __name__ == "__main__":
    main()