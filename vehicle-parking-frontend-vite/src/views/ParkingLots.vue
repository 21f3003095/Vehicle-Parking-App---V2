<template>
  <div class="p-4">
    <h2 class="text-xl font-semibold mb-4">Available Parking Lots</h2>
    <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
      <div v-for="lot in lots" :key="lot.id" class="p-4 border rounded-xl shadow">
        <h3 class="font-bold text-lg">{{ lot.name }}</h3>
        <p>{{ lot.address }}</p>
        <p>₹{{ lot.price_per_hour }} / hr</p>
        <p>Available Spots: {{ lot.available }}</p>
        <router-link :to="`/book/${lot.id}`" class="text-green-600 underline">Book Now</router-link>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import axios from '@/plugins/axios'

const lots = ref([])

onMounted(async () => {
  const res = await axios.get('/api/parking-lots')
  lots.value = res.data
})
</script>