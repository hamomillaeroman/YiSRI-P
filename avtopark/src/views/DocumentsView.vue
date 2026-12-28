<script setup>
import { ref } from 'vue'
import axios from 'axios'

const API = 'http://localhost:8000'
const tripId = ref(1)
const dateFrom = ref('2025-01-01')
const dateTo = ref('2025-12-31')
const message = ref('')

async function downloadWaybill() {
  message.value = ''
  try {
    const res = await axios.get(`${API}/api/documents/waybill/${tripId.value}`, { responseType: 'blob' })
    saveBlob(res.data, `waybill_${tripId.value}.docx`)
  } catch (e) { message.value = 'Ошибка: ' + (e.response?.data?.detail || e.message) }
}

async function downloadReport() {
  message.value = ''
  try {
    const res = await axios.get(`${API}/api/documents/mileage-report`, {
      params: { date_from: dateFrom.value, date_to: dateTo.value },
      responseType: 'blob',
    })
    saveBlob(res.data, 'mileage_report.xlsx')
  } catch (e) { message.value = 'Ошибка: ' + (e.response?.data?.detail || e.message) }
}

function saveBlob(blob, filename) {
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = filename
  document.body.appendChild(a)
  a.click()
  a.remove()
  URL.revokeObjectURL(url)
}
</script>

<template>
  <div style="padding: 1rem; max-width: 800px; margin: 0 auto">
    <h1 style="text-align: center">Документы</h1>
    <p v-if="message" style="color: red; text-align: center">{{ message }}</p>

    <div class="card" style="margin-bottom: 1.5rem">
      <h2>Путевой лист (docx)</h2>
      <label>ID рейса: <input type="number" v-model.number="tripId" /></label>
      <button @click="downloadWaybill">Скачать путевой лист</button>
    </div>

    <div class="card">
      <h2>Отчёт по пробегу и расходу (xlsx)</h2>
      <label>Период с <input type="date" v-model="dateFrom" /></label>
      <label>по <input type="date" v-model="dateTo" /></label>
      <button @click="downloadReport">Скачать отчёт</button>
    </div>
  </div>
</template>

<style scoped>
.card {
  background: #fff;
  border-radius: 12px;
  padding: 1.5rem;
  box-shadow: 0 2px 8px rgba(0,0,0,0.08);
}
.card h2 { margin-top: 0; font-size: 1.2rem; }
button { padding: 0.5rem 1rem; cursor: pointer; margin-top: 0.5rem; }
label { display: inline-block; margin-right: 1rem; }
</style>