<template>
  <div class="app-layout">
    <AppHeader />
    <main class="content">
      <RouterView /> <!-- Сюда будут подставляться наши экраны -->
    </main>
    <AppFooter />
  </div>
</template>

<script setup>
import AppHeader from './components/AppHeader.vue'
import AppFooter from './components/AppFooter.vue'
</script>

<style>
body { margin: 0; font-family: Arial, sans-serif; background: #f4f7f6; }
.app-layout { display: flex; flex-direction: column; min-height: 100vh; }
.content { padding: 20px; flex: 1; max-width: 1200px; margin: 0 auto; width: 100%; box-sizing: border-box; }
</style>