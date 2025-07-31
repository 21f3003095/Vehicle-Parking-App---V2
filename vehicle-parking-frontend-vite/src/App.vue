<!-- App.vue -->
<template>
  <div>
    <NavBar v-if="showNavbar" />
    <router-view />
  </div>
</template>

<script setup>
import { useRoute } from 'vue-router'
import NavBar from './components/NavBar.vue'

const route = useRoute()
const publicPages = ['/login', '/register']
const showNavbar = !publicPages.includes(route.path)
</script>
