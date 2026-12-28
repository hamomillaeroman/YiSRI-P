# Автопарк организации (Вариант 4)

## ПР 2: Клиентская часть
1. Установка зависимостей: `npm install`
2. Запуск проекта: `npm run dev`

### Что реализовано:
- 6+ переиспользуемых компонентов (AppHeader, AppFooter, BaseButton, FilterInput, VehicleCard, PaginationBar).
- Маршрутизация (Vue Router) для 8 экранов (включая 404).
- Слой данных вынесен в `src/api/vehicles.js` (15 тестовых записей).
- Реализован список автомобилей с фильтрацией и пагинацией.
- Форма добавления с валидацией (ошибка выводится под полем).
- Адаптивная верстка (от 360px).
## ПР 4 — Аналитика и документы
- Диаграммы: vue-chartjs + chart.js
- Документы: docxtpl (шаблон backend/templates/waybill.docx), openpyxl
- Эндпоинты:
  - GET /api/analytics/summary?date_from=&date_to=&vehicle_id=
  - GET /api/documents/waybill/{trip_id}
  - GET /api/documents/mileage-report?date_from=&date_to=&vehicle_id=