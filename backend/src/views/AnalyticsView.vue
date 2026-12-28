<script setup>
import { ref, onMounted, computed } from 'vue'
import { Chart } from 'vue-chartjs'
import {
  Chart as ChartJS, Title, Tooltip, Legend,
  LineElement, PointElement, BarElement, ArcElement,
  CategoryScale, LinearScale,
} from 'chart.js'
import axios from 'axios'

ChartJS.register(Title, Tooltip, Legend, LineElement, PointElement,
  BarElement, ArcElement, CategoryScale, LinearScale)

const API = 'http://localhost:8000'
const dateFrom = ref('2025-01-01')
const dateTo = ref('2025-12-31')
const vehicleId = ref('')
const vehicles = ref([])
const data = ref(null)
const error = ref(null)

async function loadVehicles() {
  try {
    const res = await axios.get(`${API}/api/vehicles`)
    vehicles.value = res.data ?? []
  } catch (e) { /* пусто */ }
}

async function load() {
  error.value = null
  try {
    const params = { date_from: dateFrom.value, date_to: dateTo.value }
    if (vehicleId.value) params.vehicle_id = vehicleId.value
    const res = await axios.get(`${API}/api/analytics/summary`, { params })
    data.value = res.data
  } catch (e) {
    error.value = e.response?.data?.detail || e.message
  }
}

onMounted(async () => {
  await loadVehicles()
  await load()
})

const indicators = computed(() => data.value?.indicators ?? {})
const charts = computed(() => data.value?.charts ?? {})

const lineConfig = computed(() => ({
  type: 'line',
  data: {
    labels: charts.value.mileage_by_month?.map(r => r.month) ?? [],
    datasets: [
      { label: 'Пробег, км', data: charts.value.mileage_by_month?.map(r => r.mileage) ?? [], borderColor: '#3b82f6', tension: 0.3 },
      { label: 'Расход, л', data: charts.value.mileage_by_month?.map(r => r.fuel) ?? [], borderColor: '#f59e0b', tension: 0.3 },
    ],
  },
  options: { responsive: true, plugins: { legend: { position: 'bottom' } } },
}))

const barConfig = computed(() => ({
  type: 'bar',
  data: {
    labels: charts.value.by_vehicle?.map(r => r.label) ?? [],
    datasets: [
      { label: 'Пробег, км', data: charts.value.by_vehicle?.map(r => r.mileage) ?? [], backgroundColor: '#3b82f6' },
      { label: 'Расход, л', data: charts.value.by_vehicle?.map(r => r.fuel) ?? [], backgroundColor: '#f59e0b' },
    ],
  },
  options: { responsive: true, plugins: { legend: { position: 'bottom' } } },
}))

const doughnutConfig = computed(() => ({
  type: 'doughnut',
  data: {
    labels: charts.value.top_consumers?.map(r => r.label) ?? [],
    datasets: [{
      data: charts.value.top_consumers?.map(r => r.value) ?? [],
      backgroundColor: ['#3b82f6','#f59e0b','#ef4444','#10b981','#8b5cf6','#9ca3af'],
    }],
  },
  options: { responsive: true, plugins: { legend: { position: 'bottom' } } },
}))
</script>

<template>
  <div style="padding: 1rem">
    <h1>Аналитика автопарка</h1>

    <div style="display:flex; gap:0.75rem; flex-wrap:wrap; margin-bottom:1rem">
      <label>С <input type="date" v-model="dateFrom" /></label>
      <label>По <input type="date" v-model="dateTo" /></label>
      <label>Автомобиль
        <select v-model="vehicleId">
          <option value="">Все</option>
          <option v-for="v in vehicles" :key="v.id" :value="v.id">{{ v.plate_number }} {{ v.brand }}</option>
        </select>
      </label>
      <button @click="load">Применить</button>
    </div>

    <p v-if="error" style="color:red">{{ error }}</p>

    <div v-if="data" style="display:grid; grid-template-columns:repeat(auto-fit,minmax(180px,1fr)); gap:1rem; margin-bottom:1rem">
      <div><b>Пробег:</b> {{ indicators.total_mileage }} км</div>
      <div><b>Топливо:</b> {{ indicators.total_fuel }} л</div>
      <div><b>Средний расход:</b> {{ indicators.avg_consumption_per_100km }} л/100км</div>
      <div><b>Просрочено ТО:</b> {{ indicators.overdue_maintenance }}</div>
    </div>

    <div v-if="data" style="display:grid; grid-template-columns:repeat(auto-fit,minmax(360px,1fr)); gap:1rem">
      <div><h3>По месяцам</h3><Chart :type="lineConfig.type" :data="lineConfig.data" :options="lineConfig.options" /></div>
      <div><h3>По автомобилям</h3><Chart :type="barConfig.type" :data="barConfig.data" :options="barConfig.options" /></div>
      <div><h3>Доли расхода</h3><Chart :type="doughnutConfig.type" :data="doughnutConfig.data" :options="doughnutConfig.options" /></div>
    </div>
  </div>
</template>