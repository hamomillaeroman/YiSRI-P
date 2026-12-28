<template>
  <div class="pagination">
    <BaseButton @click="$emit('prev')" :disabled="currentPage === 1">Назад</BaseButton>
    <span>Страница {{ currentPage }}</span>
    <BaseButton @click="$emit('next')">Вперед</BaseButton>
  </div>
</template>
<script setup>
import BaseButton from './BaseButton.vue'
defineProps({ currentPage: Number })
defineEmits(['prev', 'next'])
</script>
<style scoped>
.pagination { display: flex; align-items: center; gap: 15px; margin-top: 20px; }
</style>