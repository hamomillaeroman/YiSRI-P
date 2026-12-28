<template>
  <div class="card">
    <h3>{{ vehicle.brand }} {{ vehicle.model }}</h3>
    <p><strong>Госномер:</strong> {{ vehicle.plate_number }}</p>
    <p><strong>Год:</strong> {{ vehicle.year }}</p>
    <p><strong>Пробег:</strong> {{ vehicle.mileage }} км</p>
    <p><strong>Статус:</strong> {{ vehicle.status }}</p>
    <router-link :to="'/vehicles/' + vehicle.id" class="details-link">Подробнее</router-link>
  </div>
</template>
<script setup>
defineProps({ vehicle: Object })
</script>
<style scoped>
.card { border: 1px solid #ddd; padding: 15px; border-radius: 8px; background: white; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
.card h3 { margin-top: 0; color: #333; }
.details-link { display: inline-block; margin-top: 10px; color: #4CAF50; text-decoration: none; font-weight: bold; }
.details-link:hover { text-decoration: underline; }
</style>