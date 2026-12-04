<template>
  <div>
    <h2>Список автомобилей</h2>

    <!-- Фильтры -->
    <div class="filters">
      <FilterInput v-model="searchBrand" label="Фильтр по марке" />
      <FilterInput v-model="searchPlate" label="Фильтр по госномеру" />
    </div>

    <!-- Форма добавления (с валидацией) -->
    <div class="add-form">
      <h3>Добавить автомобиль</h3>
      <div class="input-group">
        <input v-model="newCar.plate_number" placeholder="Госномер (А123ВС77)" />
        <span v-if="formError" class="error">{{ formError }}</span>
      </div>
      <div class="input-group">
        <input v-model="newCar.brand" placeholder="Марка" />
      </div>
      <BaseButton @click="addCar">Добавить</BaseButton>
    </div>

    <!-- Список карточек -->
    <div v-if="paginatedVehicles.length > 0" class="list">
      <VehicleCard 
        v-for="car in paginatedVehicles" 
        :key="car.id" 
        :vehicle="car" 
      />
    </div>
    <div v-else>Загрузка данных или ничего не найдено...</div>

    <!-- Пагинация -->
    <PaginationBar 
      :current-page="currentPage" 
      @prev="currentPage--" 
      @next="currentPage++" 
    />
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { getVehicles, createVehicle } from '../api/vehicles'
import FilterInput from '../components/FilterInput.vue'
import VehicleCard from '../components/VehicleCard.vue'
import PaginationBar from '../components/PaginationBar.vue'
import BaseButton from '../components/BaseButton.vue'

const vehicles = ref([])
const searchBrand = ref('')
const searchPlate = ref('')
const currentPage = ref(1)
const itemsPerPage = 5

// Данные для формы
const newCar = ref({ 
  plate_number: '', 
  brand: 'Новая', 
  model: 'Модель', 
  year: 2023, 
  mileage: 0, 
  status: 'в эксплуатации' 
})
const formError = ref('')

onMounted(async () => {
  vehicles.value = await getVehicles()
})

// Фильтрация
const filteredVehicles = computed(() => {
  return vehicles.value.filter(v => 
    (v.brand || '').toLowerCase().includes(searchBrand.value.toLowerCase()) &&
    (v.plate_number || '').toLowerCase().includes(searchPlate.value.toLowerCase())
  )
})

// Пагинация
const paginatedVehicles = computed(() => {
  const start = (currentPage.value - 1) * itemsPerPage
  return filteredVehicles.value.slice(start, start + itemsPerPage)
})

// Валидация и добавление (через сервер)
const addCar = async () => {
  formError.value = ''
  if (newCar.value.plate_number.length < 6) {
    formError.value = 'Госномер должен быть не короче 6 символов!'
    return
  }
  
  try {
    const createdCar = await createVehicle(newCar.value)
    vehicles.value.unshift(createdCar)
    newCar.value.plate_number = ''
  } catch (error) {
    // Выводим текст ошибки от сервера ("Автомобиль с таким госномером уже существует...")
    formError.value = error.message
  }
}
</script>

<style scoped>
.filters { display: flex; flex-wrap: wrap; margin-bottom: 20px; }
.add-form { background: white; padding: 15px; margin-bottom: 20px; border-radius: 8px; border: 1px solid #ddd; }
.input-group { margin-bottom: 10px; }
.input-group input { padding: 8px; width: 250px; border: 1px solid #ccc; border-radius: 4px; }
.error { color: red; font-size: 12px; display: block; margin-top: 5px; }
.list { display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 15px; }
</style>

