<template>
  <div class="filter-group">
    <label>{{ label }}</label>
    <input :value="modelValue" @input="$emit('update:modelValue', $event.target.value)" type="text" placeholder="Введите..." />
  </div>
</template>
<script setup>
defineProps({ label: String, modelValue: String })
</script>
<style scoped>
.filter-group { display: flex; flex-direction: column; margin-right: 15px; margin-bottom: 15px; }
label { font-size: 14px; color: #333; margin-bottom: 5px; font-weight: bold; }
input { padding: 8px; border: 1px solid #ccc; border-radius: 4px; width: 200px; }
</style>