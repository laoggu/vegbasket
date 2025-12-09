import { createRouter, createWebHistory } from 'vue-router'
import Home from '../views/Home.vue'
import Users from '../views/Users.vue'
import GraphQLQuery from '../views/GraphQLQuery.vue'

const routes = [
  {
    path: '/',
    name: 'Home',
    component: Home
  },
  {
    path: '/users',
    name: 'Users',
    component: Users
  },
    {
        path: '/gq',          // ← 不再是 /graphql
        name: 'GraphQLQuery',
        component: () => import('../views/GraphQLQuery.vue')
    },

    {
        path: '/survey',
        name: 'Survey',
        component: () => import('../views/Survey.vue')
    }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router


