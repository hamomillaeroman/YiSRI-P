const addCar = async () => {
  formError.value = ''
  if (newCar.value.plate_number.length < 6) {
    formError.value = 'Госномер должен быть не короче 6 символов!'
    return
  }
  
  try {
    const createdCar = await createVehicle(newCar.value)
    vehicles.value.unshift(createdCar)
    // Полностью очищаем форму после успешного добавления
    newCar.value = { 
      plate_number: '', 
      brand: '', 
      model: '', 
      year: 2023, 
      mileage: 0, 
      status: 'в эксплуатации' 
    }
  } catch (error) {
    formError.value = error.message
  }
}