<template>
  <button :class="['btn', type]" @click="$emit('click')">
    <slot></slot>
  </button>
</template>
<script setup>
defineProps({ type: { type: String, default: 'primary' } })
</script>
<style scoped>
.btn { padding: 8px 15px; border: none; border-radius: 4px; cursor: pointer; color: white; font-size: 14px; }
.primary { background: #4CAF50; }
.danger { background: #f44336; }
.btn:disabled { background: #ccc; cursor: not-allowed; }
</style>