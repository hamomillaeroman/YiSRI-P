// src/api/vehicles.js
const mockVehicles = [
  { id: 1, plate: 'А123ВС77', brand: 'Toyota', model: 'Camry', year: 2019, mileage: 152000, status: 'в эксплуатации' },
  { id: 2, plate: 'В456ЕК50', brand: 'Kia', model: 'Rio', year: 2021, mileage: 87000, status: 'в эксплуатации' },
  { id: 3, plate: 'Е789МН99', brand: 'Ford', model: 'Focus', year: 2018, mileage: 201300, status: 'на ТО' },
  { id: 4, plate: 'К321ОР77', brand: 'Volkswagen', model: 'Polo', year: 2020, mileage: 64000, status: 'в эксплуатации' },
  { id: 5, plate: 'М555СТ50', brand: 'Skoda', model: 'Octavia', year: 2017, mileage: 245000, status: 'списан' },
  { id: 6, plate: 'Н111УХ77', brand: 'Nissan', model: 'Qashqai', year: 2022, mileage: 35000, status: 'в эксплуатации' },
  { id: 7, plate: 'О222АВ99', brand: 'Hyundai', model: 'Solaris', year: 2020, mileage: 98000, status: 'в эксплуатации' },
  { id: 8, plate: 'Р333ВС77', brand: 'Toyota', model: 'Corolla', year: 2021, mileage: 45000, status: 'в эксплуатации' },
  { id: 9, plate: 'С444ЕК50', brand: 'Renault', model: 'Logan', year: 2016, mileage: 320000, status: 'на ТО' },
  { id: 10, plate: 'Т555МН99', brand: 'Mazda', model: '6', year: 2019, mileage: 110000, status: 'в эксплуатации' },
  { id: 11, plate: 'У666ОР77', brand: 'Lada', model: 'Vesta', year: 2022, mileage: 15000, status: 'в эксплуатации' },
  { id: 12, plate: 'Ф777СТ50', brand: 'Kia', model: 'Sportage', year: 2018, mileage: 135000, status: 'списан' },
  { id: 13, plate: 'Х888УХ77', brand: 'Ford', model: 'Transit', year: 2015, mileage: 280000, status: 'в эксплуатации' },
  { id: 14, plate: 'Ц999АВ99', brand: 'Mercedes', model: 'Sprinter', year: 2021, mileage: 55000, status: 'в эксплуатации' },
  { id: 15, plate: 'Ч000ВС77', brand: 'Toyota', model: 'Hiace', year: 2014, mileage: 310000, status: 'на ТО' }
];

export const getVehicles = async () => {
  return new Promise((resolve) => {
    setTimeout(() => resolve(mockVehicles), 300); 
  });
};