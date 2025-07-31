<template>
  <div class="p-6 space-y-10 bg-gray-50 min-h-screen">
    <h2 class="text-3xl font-bold text-gray-800">Summary</h2>

    <!-- Admin View -->
    <div v-if="isAdmin" class="grid grid-cols-1 md:grid-cols-2 gap-8">
      <div class="bg-white p-6 rounded-lg shadow">
        <h4 class="text-lg font-semibold mb-4">Revenue per Parking Lot</h4>
        <DoughnutChart v-if="revenueChartData" :data="revenueChartData" />
        <p v-else class="text-sm text-gray-500">No revenue data available.</p>
      </div>

      <div class="bg-white p-6 rounded-lg shadow">
        <h4 class="text-lg font-semibold mb-4">Availability per Lot</h4>
        <BarChart v-if="availabilityChartData" :data="availabilityChartData" />
        <p v-else class="text-sm text-gray-500">No availability data available.</p>
      </div>
    </div>

    <!-- User View -->
    <div v-else>
      <h4 class="text-xl font-semibold mb-4">My Active Bookings</h4>

      <div v-if="activeBookings.length === 0" class="text-gray-500">
        You have no active bookings.
      </div>

      <div v-else class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-10">
        <div
          v-for="booking in activeBookings"
          :key="booking.id"
          class="bg-white p-4 rounded-lg shadow hover:shadow-md transition flex flex-col justify-between"
        >
          <div>
            <h5 class="font-semibold text-lg mb-1 text-blue-800">Lot: {{ booking.lot_name }}</h5>
            <p class="text-sm text-gray-700">Spot ID: {{ booking.spot_id }}</p>
            <p class="text-sm text-gray-700">Start: {{ formatDate(booking.start_time) }}</p>
            <p class="text-sm text-gray-700">End: <span class="text-red-600 font-medium">Still Active</span></p>
            <p class="text-sm text-gray-700 font-medium">Cost: ₹{{ booking.cost ?? 0 }}</p>
          </div>
          <button
            @click="releaseBooking(booking.id)"
            class="mt-4 px-3 py-1 bg-red-500 text-white text-sm rounded hover:bg-red-600"
          >
            Release
          </button>
        </div>
      </div>

      <div v-if="releasedBookings.length > 0">
        <h4 class="text-xl font-semibold mb-4">Booking History</h4>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-10">
          <div
            v-for="booking in releasedBookings"
            :key="booking.id"
            class="bg-gray-100 p-4 rounded-lg border shadow-sm"
          >
            <h5 class="font-semibold text-lg text-gray-700 mb-1">Lot: {{ booking.lot_name }}</h5>
            <p class="text-sm text-gray-700">Spot ID: {{ booking.spot_id }}</p>
            <p class="text-sm text-gray-700">Start: {{ formatDate(booking.start_time) }}</p>
            <p class="text-sm text-gray-700">End: {{ formatDate(booking.end_time) }}</p>
            <p class="text-sm text-gray-700 font-medium">
              Status: <span class="text-green-600">Released</span>
            </p>
            <p class="text-sm text-gray-700">Cost: ₹{{ booking.cost ?? 0 }}</p>
          </div>
        </div>
      </div>

      <div class="bg-white p-6 rounded-lg shadow">
        <h5 class="text-lg font-semibold mb-4">Bookings per Lot</h5>
        <BarChart v-if="userChartData" :data="userChartData" />
        <p v-else class="text-sm text-gray-500">No chart data available.</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useStore } from 'vuex'
import DoughnutChart from '@/components/DoughnutChart.vue'
import BarChart from '@/components/BarChart.vue'

const store = useStore()

const user = computed(() => store.getters.getUser)
const isAdmin = computed(() => user.value?.is_admin)

const revenueChartData = ref(null)
const availabilityChartData = ref(null)
const userChartData = ref(null)
const userBookings = ref([])

const activeBookings = computed(() =>
  userBookings.value.filter(b => b.end_time === 'Active')
)
const releasedBookings = computed(() =>
  userBookings.value.filter(b => b.end_time !== 'Active')
)

const formatDate = iso => new Date(iso).toLocaleString()

const fetchUserBookings = async () => {
  try {
    await store.dispatch('fetchReservations', user.value.id)
    const bookings = store.getters.userReservations || []
    userBookings.value = Array.isArray(bookings) ? bookings : []

    const lotCounts = {}
    bookings.forEach(b => {
      lotCounts[b.lot_name] = (lotCounts[b.lot_name] || 0) + 1
    })

    userChartData.value = {
      labels: Object.keys(lotCounts),
      datasets: [{
        label: 'Bookings per Lot',
        data: Object.values(lotCounts),
        backgroundColor: '#0077b6'
      }]
    }
  } catch (err) {
    console.error('Failed to fetch bookings:', err)
    userBookings.value = []
  }
}

const releaseBooking = async (reservationId) => {
  try {
    await store.dispatch('releaseSpot', reservationId)
    await fetchUserBookings()
  } catch (err) {
    alert('Failed to release booking.')
  }
}

onMounted(async () => {
  if (!user.value?.id) return

  if (isAdmin.value) {
    await store.dispatch('fetchAdminSummary')
    const summary = store.getters.adminSummary || []

    if (summary.length > 0) {
      revenueChartData.value = {
        labels: summary.map(l => l.lot_name),
        datasets: [{
          label: 'Revenue',
          data: summary.map(l => l.total_revenue),
          backgroundColor: ['#0077b6', '#00b4d8', '#90e0ef', '#caf0f8', '#03045e']
        }]
      }

      availabilityChartData.value = {
        labels: summary.map(l => l.lot_name),
        datasets: [
          {
            label: 'Available',
            data: summary.map(l => l.available),
            backgroundColor: '#90be6d'
          },
          {
            label: 'Occupied',
            data: summary.map(l => l.occupied),
            backgroundColor: '#f94144'
          }
        ]
      }
    }
  } else {
    await fetchUserBookings()
  }
})
</script>
