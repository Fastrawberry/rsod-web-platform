import { createRouter, createWebHistory } from 'vue-router'
import inference from '../views/inference.vue'

const routes = [
  {
    path: '/',
    name: 'inference',
    component: inference,
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
