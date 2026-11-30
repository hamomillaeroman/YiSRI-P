import { createApp } from 'vue'
import './style.css'
import App from './App.vue'
import router from './router' // <-- Вот эта строчка подключает роутер

const app = createApp(App)

app.use(router) // <-- И вот эта строчка его активирует

app.mount('#app')