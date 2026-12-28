import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  { path: '/', redirect: '/vehicles' },
  { path: '/login', component: () => import('../views/LoginView.vue') },
  { path: '/vehicles', component: () => import('../views/VehiclesListView.vue') },
  { path: '/vehicles/:id', component: () => import('../views/VehicleDetailView.vue') },
  { path: '/drivers', component: () => import('../views/DriversListView.vue') },
  { path: '/trips', component: () => import('../views/TripsListView.vue') },
  { path: '/maintenance', component: () => import('../views/MaintenanceView.vue') },
  { path: '/analytics', component: () => import('../views/AnalyticsView.vue') },
  { path: '/documents', component: () => import('../views/DocumentsView.vue') },
  { path: '/:pathMatch(.*)*', component: () => import('../views/NotFoundView.vue') }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router