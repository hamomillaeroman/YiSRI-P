<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const API = 'http://localhost:8000'
const trips = ref([])
const error = ref(null)

async function loadTrips() {
  error.value = null
  try {
    const res = await axios.get(`${API}/api/trips`)
    trips.value = res.data
  } catch (e) {
    error.value = e.response?.data?.detail || e.message
  }
}

async function downloadWaybill(id) {
  try {
    const res = await axios.get(`${API}/api/documents/waybill/${id}`, { responseType: 'blob' })
    const url = URL.createObjectURL(res.data)
    const a = document.createElement('a')
    a.href = url
    a.download = `waybill_${id}.docx`
    document.body.appendChild(a)
    a.click()
    a.remove()
    URL.revokeObjectURL(url)
  } catch (e) {
    alert('Ошибка: ' + (e.response?.data?.detail || e.message))
  }
}

onMounted(loadTrips)
</script>

<template>
  <div style="padding: 1rem">
    <h1>Рейсы</h1>
    <p v-if="error" style="color: red">{{ error }}</p>

    <table border="1" cellpadding="6" style="border-collapse: collapse; width: 100%">
      <thead>
        <tr>
          <th>ID</th>
          <th>Авто ID</th>
          <th>Водитель ID</th>
          <th>Маршрут</th>
          <th>Пробег, км</th>
          <th>Топливо, л</th>
          <th>Дата</th>
          <th>Документ</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="t in trips" :key="t.id">
          <td>{{ t.id }}</td>
          <td>{{ t.vehicle_id }}</td>
          <td>{{ t.driver_id }}</td>
          <td>{{ t.route }}</td>
          <td>{{ t.mileage }}</td>
          <td>{{ Number(t.fuel_consumed || 0).toFixed(2) }}</td>
          <td>{{ t.trip_date || '—' }}</td>
          <td><button @click="downloadWaybill(t.id)">Путевой лист</button></td>
        </tr>
      </tbody>
    </table>
  </div>
</template>