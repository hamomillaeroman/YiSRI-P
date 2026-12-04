export const getVehicles = async () => {
  try {
    // Делаем запрос к нашему серверу FastAPI
    const response = await fetch('http://127.0.0.1:8000/api/vehicles');
    if (!response.ok) {
      throw new Error('Ошибка при загрузке данных');
    }
    const data = await response.json();
    return data;
  } catch (error) {
    console.error(error);
    return []; // Если сервер выключен, вернем пустой массив
  }
};
export const createVehicle = async (vehicleData) => {
  const response = await fetch('http://127.0.0.1:8000/api/vehicles', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(vehicleData),
  });
  
  if (!response.ok) {
    const errorData = await response.json();
    // Выбрасываем ошибку с текстом от сервера
    throw new Error(errorData.detail || 'Ошибка при создании автомобиля');
  }
  return await response.json();
};