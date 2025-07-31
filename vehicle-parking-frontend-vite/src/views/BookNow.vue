<template>
  <div class="booking-wrapper">
    <div class="booking-card">
      <h2 class="title">Book Parking Spot</h2>
      <p class="subtitle">Lot ID: {{ lotId }}</p>

      <form @submit.prevent="handleBooking" class="booking-form">
        <label class="block font-medium">Vehicle Number</label>
        <input
          v-model="vehicle_number"
          class="w-full p-2 border rounded mb-4 uppercase "
          required
          placeholder="Enter vehicle number"
        />

        <button type="submit" class="w-full bg-indigo-600 text-white p-2 rounded hover:bg-indigo-700">
          Confirm Booking
        </button>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref , watch} from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useStore } from 'vuex'

const vehicle_number = ref('')
const route = useRoute()

watch(vehicle_number, (newValue) => {
  vehicle_number.value = newValue.toUpperCase()
})
const router = useRouter()
const store = useStore()

const lotId = route.params.id

const handleBooking = async () => {
  const user = JSON.parse(localStorage.getItem('user'))
  try {
    await store.dispatch('bookSpot', {
      lotId: lotId,
      userId: user.id,
      vehicle_number: vehicle_number.value
    })
    router.push('/summary')
  } catch (err) {
    alert('Booking failed')
  }
}
</script>

<style scoped>
.booking-wrapper {
  min-height: 100vh;
  background-color: #f4f6f8;
  display: flex;
  justify-content: center;
  padding: 40px 20px;
}

.booking-card {
  width: 100%;
  height: 300px;
  overflow-y: auto;
  max-width: 400px;
  background: #fff;
  padding: 28px;
  border-radius: 12px;
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.06);
}

.title {
  font-size: 22px;
  font-weight: 600;
  text-align: center;
  color: #333;
  margin-bottom: 4px;
}

.subtitle {
  text-align: center;
  font-size: 14px;
  color: #555;
  margin-bottom: 20px;
}

.booking-form label {
  font-size: 14px;
  margin-bottom: 6px;
  color: #444;
}
</style>
