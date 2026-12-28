from datetime import date
from io import BytesIO
from pathlib import Path

from docxtpl import DocxTemplate
from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.responses import Response
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from sqlalchemy import func
from sqlalchemy.orm import Session

from database import SessionLocal
import models

router = APIRouter(prefix="/api/documents", tags=["documents"])

TEMPLATES_DIR = Path(__file__).resolve().parent / "templates"
DOCX_MIME = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
XLSX_MIME = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/waybill/{trip_id}")
def get_waybill(trip_id: int, db: Session = Depends(get_db)):
    trip = db.query(models.Trip).filter(models.Trip.id == trip_id).first()
    if not trip:
        raise HTTPException(status_code=404, detail="Рейс не найден")

    vehicle = db.query(models.Vehicle).filter(models.Vehicle.id == trip.vehicle_id).first()
    driver = db.query(models.Driver).filter(models.Driver.id == trip.driver_id).first()

    tpl = DocxTemplate(TEMPLATES_DIR / "waybill.docx")
    tpl.render({
        "trip": {
            "id": trip.id,
            "route": trip.route,
            "trip_date": trip.trip_date.strftime("%d.%m.%Y") if trip.trip_date else "—",
            "mileage": trip.mileage,
            "fuel_consumed": round(float(trip.fuel_consumed or 0), 2),
        },
        "vehicle": {
            "plate_number": vehicle.plate_number if vehicle else "—",
            "brand": vehicle.brand if vehicle else "—",
            "model": vehicle.model if vehicle else "—",
            "year": vehicle.year if vehicle else "—",
            "mileage": vehicle.mileage if vehicle else "—",
        },
        "driver": {
            "last_name": driver.last_name if driver else "—",
            "first_name": driver.first_name if driver else "",
            "license_number": driver.license_number if driver else "—",
        },
        "generated_at": date.today().strftime("%d.%m.%Y"),
    })

    buf = BytesIO()
    tpl.save(buf)
    return Response(
        content=buf.getvalue(),
        media_type=DOCX_MIME,
        headers={"Content-Disposition": f'attachment; filename="waybill_{trip_id}.docx"'},
    )


@router.get("/mileage-report")
def get_mileage_report(
    date_from: date = Query(...),
    date_to: date = Query(...),
    vehicle_id: int | None = Query(None),
    db: Session = Depends(get_db),
):
    q = (
        db.query(
            models.Vehicle.plate_number,
            models.Vehicle.brand,
            models.Vehicle.model,
            func.coalesce(func.sum(models.Trip.mileage), 0).label("mileage"),
            func.coalesce(func.sum(models.Trip.fuel_consumed), 0).label("fuel"),
        )
        .join(models.Vehicle, models.Vehicle.id == models.Trip.vehicle_id)
        .filter(models.Trip.trip_date >= date_from)
        .filter(models.Trip.trip_date <= date_to)
        .group_by(models.Vehicle.id, models.Vehicle.plate_number, models.Vehicle.brand, models.Vehicle.model)
        .order_by(func.sum(models.Trip.mileage).desc())
    )
    if vehicle_id is not None:
        q = q.filter(models.Trip.vehicle_id == vehicle_id)

    rows = q.all()

    wb = Workbook()
    ws = wb.active
    ws.title = "Пробег и расход"

    ws["A1"] = "Отчёт по пробегу и расходу топлива"
    ws["A1"].font = Font(bold=True, size=14)
    ws["A2"] = f"Период: {date_from:%d.%m.%Y} – {date_to:%d.%m.%Y}"
    ws["A3"] = "Автомобиль: все" if vehicle_id is None else f"ID автомобиля: {vehicle_id}"
    ws["A4"] = f"Дата формирования: {date.today():%d.%m.%Y}"

    headers = ["Госномер", "Марка", "Модель", "Пробег, км", "Расход, л", "Средний расход, л/100 км"]
    for col, h in enumerate(headers, start=1):
        c = ws.cell(row=6, column=col, value=h)
        c.font = Font(bold=True)
        c.alignment = Alignment(horizontal="center", wrap_text=True)

    r = 7
    total_mileage = 0
    total_fuel = 0.0
    for row in rows:
        mileage = int(row.mileage or 0)
        fuel = float(row.fuel or 0)
        avg = round(fuel / mileage * 100, 2) if mileage > 0 else 0.0
        ws.cell(row=r, column=1, value=row.plate_number)
        ws.cell(row=r, column=2, value=row.brand)
        ws.cell(row=r, column=3, value=row.model)
        ws.cell(row=r, column=4, value=mileage)
        ws.cell(row=r, column=5, value=round(fuel, 2))
        ws.cell(row=r, column=6, value=avg)
        total_mileage += mileage
        total_fuel += fuel
        r += 1

    total_avg = round(total_fuel / total_mileage * 100, 2) if total_mileage > 0 else 0.0
    ws.cell(row=r, column=3, value="ИТОГО").font = Font(bold=True)
    ws.cell(row=r, column=4, value=total_mileage).font = Font(bold=True)
    ws.cell(row=r, column=5, value=round(total_fuel, 2)).font = Font(bold=True)
    ws.cell(row=r, column=6, value=total_avg).font = Font(bold=True)

    for i, w in enumerate([14, 14, 14, 14, 14, 22], start=1):
        ws.column_dimensions[chr(64 + i)].width = w

    buf = BytesIO()
    wb.save(buf)
    return Response(
        content=buf.getvalue(),
        media_type=XLSX_MIME,
        headers={"Content-Disposition": 'attachment; filename="mileage_report.xlsx"'},
    )