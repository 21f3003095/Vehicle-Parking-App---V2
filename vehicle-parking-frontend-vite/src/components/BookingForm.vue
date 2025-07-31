<template>
  <form @submit.prevent="$emit('submit', vehicleNumber)">
    <div class="mb-3">
      <label class="block font-medium">Vehicle Number</label>
      <input v-model="vehicleNumber" class="w-full p-2 border rounded" required />
    </div>
    <button type="submit" class="w-full bg-indigo-600 text-white p-2 rounded hover:bg-indigo-700">Confirm Booking</button>
  </form>
</template>

<script setup>
import { ref } from 'vue'

const vehicleNumber = ref('')
</script>