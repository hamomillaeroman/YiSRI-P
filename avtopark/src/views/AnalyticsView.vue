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

async function downloadReport() {
  try {
    const params = { date_from: dateFrom.value, date_to: dateTo.value }
    if (vehicleId.value) params.vehicle_id = vehicleId.value
    const res = await axios.get(`${API}/api/documents/mileage-report`, {
      params, responseType: 'blob',
    })
    const url = URL.createObjectURL(res.data)
    const a = document.createElement('a')
    a.href = url
    a.download = 'mileage_report.xlsx'
    document.body.appendChild(a)
    a.click()
    a.remove()
    URL.revokeObjectURL(url)
  } catch (e) {
    error.value = 'Ошибка выгрузки отчёта: ' + (e.response?.data?.detail || e.message)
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
      { label: 'Пробег, км', data: charts.value.mileage_by_month?.map(r => r.mileage) ?? [], borderColor: '#3b82f6', backgroundColor: 'rgba(59,130,246,0.1)', tension: 0.3 },
      { label: 'Расход, л', data: charts.value.mileage_by_month?.map(r => Number(r.fuel.toFixed(2))) ?? [], borderColor: '#f59e0b', backgroundColor: 'rgba(245,158,11,0.1)', tension: 0.3 },
    ],
  },
  options: {
    responsive: true,
    plugins: { legend: { position: 'bottom' } },
    scales: {
      x: { title: { display: true, text: 'Месяц' } },
      y: { title: { display: true, text: 'км / л' }, beginAtZero: true },
    },
  },
}))

const barConfig = computed(() => ({
  type: 'bar',
  data: {
    labels: charts.value.by_vehicle?.slice(0, 10).map(r => r.label) ?? [],
    datasets: [
      { label: 'Пробег, км', data: charts.value.by_vehicle?.slice(0, 10).map(r => r.mileage) ?? [], backgroundColor: '#3b82f6' },
      { label: 'Расход, л', data: charts.value.by_vehicle?.slice(0, 10).map(r => Number(r.fuel.toFixed(1))) ?? [], backgroundColor: '#f59e0b' },
    ],
  },
  options: {
    responsive: true,
    plugins: { legend: { position: 'bottom' } },
    scales: { y: { title: { display: true, text: 'км / л' }, beginAtZero: true } },
  },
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
  options: {
    responsive: true,
    plugins: { legend: { position: 'bottom' } },
  },
}))
</script>

<template>
  <div style="padding: 1rem; max-width: 1200px; margin: 0 auto">
    <h1 style="text-align: center">Аналитика автопарка</h1>

    <div class="filters" style="display:flex; gap:1rem; flex-wrap:wrap; margin-bottom:1rem; justify-content:center">
      <label>Период с
        <input type="date" v-model="dateFrom" />
      </label>
      <label>по
        <input type="date" v-model="dateTo" />
      </label>
      <label>Автомобиль
        <select v-model="vehicleId">
          <option value="">Все</option>
          <option v-for="v in vehicles" :key="v.id" :value="v.id">{{ v.plate_number }} {{ v.brand }}</option>
        </select>
      </label>
      <button @click="load">Применить</button>
      <button @click="downloadReport">Скачать отчёт (xlsx)</button>
    </div>

    <p v-if="error" style="color:red; text-align:center">{{ error }}</p>

    <div v-if="data" class="cards" style="display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:1rem; margin-bottom:1.5rem">
      <div class="card">
        <div class="card-title">Общий пробег</div>
        <div class="card-value">{{ indicators.total_mileage }} <small>км</small></div>
      </div>
      <div class="card">
        <div class="card-title">Расход топлива</div>
        <div class="card-value">{{ Number(indicators.total_fuel).toFixed(1) }} <small>л</small></div>
      </div>
      <div class="card">
        <div class="card-title">Средний расход</div>
        <div class="card-value">{{ indicators.avg_consumption_per_100km }} <small>л/100 км</small></div>
      </div>
      <div class="card">
        <div class="card-title">Просрочено ТО</div>
        <div class="card-value">{{ indicators.overdue_maintenance }} <small>шт.</small></div>
      </div>
    </div>

    <div v-if="data" class="charts" style="display:grid; grid-template-columns:1fr; gap:1.5rem">
      <div class="chart-box">
        <h3>Динамика пробега и расхода по месяцам</h3>
        <Chart :type="lineConfig.type" :data="lineConfig.data" :options="lineConfig.options" />
      </div>
      <div class="chart-box">
        <h3>Пробег и расход по автомобилям (топ-10)</h3>
        <Chart :type="barConfig.type" :data="barConfig.data" :options="barConfig.options" />
      </div>
      <div class="chart-box">
        <h3>Доля расхода топлива (топ-5 + Остальные)</h3>
        <Chart :type="doughnutConfig.type" :data="doughnutConfig.data" :options="doughnutConfig.options" />
      </div>
    </div>
  </div>
</template>

<style scoped>
.card {
  background: #fff;
  border-radius: 12px;
  padding: 1rem;
  text-align: center;
  box-shadow: 0 2px 8px rgba(0,0,0,0.08);
}
.card-title { color: #555; font-size: 0.95rem; margin-bottom: 0.5rem; }
.card-value { font-size: 1.6rem; font-weight: bold; color: #2e7d32; }
.card-value small { font-size: 0.9rem; color: #666; }
.chart-box {
  background: #fff;
  border-radius: 12px;
  padding: 1rem;
  box-shadow: 0 2px 8px rgba(0,0,0,0.08);
}
.chart-box h3 { text-align: center; margin-top: 0; color: #333; }
@media (max-width: 400px) {
  .cards { grid-template-columns: 1fr; }
}
</style>
