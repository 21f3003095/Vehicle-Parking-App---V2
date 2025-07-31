<template>
  <div class="bg-slate-100 min-h-screen antialiased font-sans">
    <div class="container mx-auto p-4 sm:p-6 lg:p-8">
      
      <!-- Header -->
      <header class="mb-10">
        <h1 class="text-3xl sm:text-4xl font-bold text-slate-900 tracking-tight">Dashboard</h1>
        <p class="text-slate-600 mt-2">An overview of all parking activity.</p>
      </header>

      <!-- Loading State -->
      <div v-if="isLoading" class="flex justify-center items-center py-20">
        <div class="w-12 h-12 border-4 border-indigo-600 border-t-transparent rounded-full animate-spin"></div>
      </div>

      <!-- Content -->
      <div v-else>
        <!-- Admin View -->
        <div v-if="isAdmin" class="grid grid-cols-1 lg:grid-cols-2 gap-6 lg:gap-8">
          <!-- Revenue Card -->
          <div class="bg-white rounded-lg shadow-sm p-6">
            <h3 class="text-lg font-semibold text-slate-800 mb-4">Revenue per Lot</h3>
            <DoughnutChart v-if="adminRevenueData?.datasets[0].data.length" :data="adminRevenueData" />
            <div v-else class="text-center py-8 px-4">
              <svg xmlns="http://www.w3.org/2000/svg" class="mx-auto h-12 w-12 text-slate-300" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1"><path stroke-linecap="round" stroke-linejoin="round" d="M11 3.055A9.001 9.001 0 1020.945 13H11V3.055z" /><path stroke-linecap="round" stroke-linejoin="round" d="M20.488 9H15V3.512A9.025 9.025 0 0120.488 9z" /></svg>
              <p class="text-slate-500 mt-2">No revenue data is available.</p>
            </div>
          </div>
          <!-- Availability Card -->
          <div class="bg-white rounded-lg shadow-sm p-6">
            <h3 class="text-lg font-semibold text-slate-800 mb-4">Parking Availability</h3>
            <BarChart v-if="adminAvailabilityData?.datasets[0].data.length" :data="adminAvailabilityData" />
             <div v-else class="text-center py-8 px-4">
              <svg xmlns="http://www.w3.org/2000/svg" class="mx-auto h-12 w-12 text-slate-300" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1"><path stroke-linecap="round" stroke-linejoin="round" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" /></svg>
              <p class="text-slate-500 mt-2">No availability data is available.</p>
            </div>
          </div>
        </div>

        <!-- User View -->
        <div v-else class="flex flex-col gap-10">
          <!-- Active Bookings -->
          <section>
            <h2 class="text-2xl font-semibold text-slate-800 mb-5">Active Bookings</h2>
            <div v-if="activeBookings.length > 0" class="grid gap-6 sm:grid-cols-2 xl:grid-cols-3">
              <!-- Active Booking Card -->
              <div v-for="booking in activeBookings" :key="booking.id" class="bg-white rounded-lg shadow-sm border border-slate-200 overflow-hidden flex flex-col">
                <div class="p-5 flex-grow">
                  <div class="flex justify-between items-center mb-3">
                    <h4 class="text-base font-semibold text-indigo-700">{{ booking.lot_name }}</h4>
                    <span class="px-2.5 py-0.5 text-xs font-medium rounded-full bg-green-100 text-green-800">Active</span>
                  </div>
                  <div class="space-y-2.5 text-sm">
                    <div class="flex justify-between items-center"><span class="text-slate-500">Spot ID</span><span class="font-medium text-slate-700">{{ booking.spot_id }}</span></div>
                    <div class="flex justify-between items-center"><span class="text-slate-500">Vehicle</span><span class="font-medium text-slate-700">{{ booking.vehicle_number }}</span></div>
                    <div class="flex justify-between items-center"><span class="text-slate-500">Arrival</span><span class="font-medium text-slate-700">{{ formatDate(booking.start_time) }}</span></div>
                    <div class="flex justify-between items-center"><span class="text-slate-500">Duration</span><span class="font-medium text-slate-700">{{ getBookingDuration(booking.start_time) }}</span></div>
                  </div>
                </div>
                <div class="bg-slate-50 p-3">
                  <button @click="releaseBooking(booking.id)" class="w-full bg-red-500 text-white font-semibold py-2 px-4 rounded-md hover:bg-red-600 focus:outline-none focus:ring-2 focus:ring-red-500 focus:ring-opacity-50 transition-colors text-sm">
                    Release Spot
                  </button>
                </div>
              </div>
            </div>
            <div v-else class="bg-white rounded-lg shadow-sm border border-slate-200 text-center py-12 px-4">
              <p class="text-slate-500">You have no active bookings.</p>
            </div>
          </section>

          <!-- Booking History & Summary Chart -->
          <div class="grid grid-cols-1 lg:grid-cols-5 gap-10">
            <section class="lg:col-span-3">
              <h2 class="text-2xl font-semibold text-slate-800 mb-5">Booking History</h2>
              <div v-if="releasedBookings.length > 0" class="space-y-3">
                <!-- Released Booking Card -->
                <div v-for="booking in releasedBookings" :key="booking.id" class="bg-white rounded-lg shadow-sm border border-slate-200 p-4 transition-shadow hover:shadow-md">
                  <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between">
                     <div class="mb-3 sm:mb-0">
                        <h4 class="font-semibold text-slate-800">{{ booking.lot_name }}</h4>
                        <p class="text-sm text-slate-500">Spot {{ booking.spot_id }} &middot; {{ booking.vehicle_number }}</p>
                     </div>
                     <div class="flex items-center justify-between sm:justify-end sm:gap-6 text-sm">
                        <div class="text-left sm:text-right">
                           <p class="text-slate-500">Arrival</p>
                           <p class="font-medium text-slate-600">{{ formatDate(booking.start_time) }}</p>
                        </div>
                        <div class="text-right">
                           <p class="text-slate-500">Departure</p>
                           <p class="font-medium text-slate-600">{{ formatDate(booking.end_time) }}</p>
                        </div>
                     </div>
                  </div>
                </div>
              </div>
              <div v-else class="bg-white rounded-lg shadow-sm border border-slate-200 text-center py-12 px-4">
                <svg xmlns="http://www.w3.org/2000/svg" class="mx-auto h-12 w-12 text-slate-300" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.5"><path stroke-linecap="round" stroke-linejoin="round" d="M5 8h14M5 8a2 2 0 110-4h14a2 2 0 110 4M5 8v10a2 2 0 002 2h10a2 2 0 002-2V8m-9 4h4" /></svg>
                <p class="text-slate-500 mt-3">Your booking history is empty.</p>
              </div>
            </section>

            <section class="lg:col-span-2">
              <h2 class="text-2xl font-semibold text-slate-800 mb-5">Summary</h2>
              <div class="bg-white rounded-lg shadow-sm p-6 border border-slate-200">
                <h3 class="text-base font-semibold text-slate-800 mb-4">Bookings Per Lot</h3>
                <BarChart v-if="userBookingChartData?.datasets[0].data.length" :data="userBookingChartData" />
                <div v-else class="text-center py-8 px-4">
                  <svg xmlns="http://www.w3.org/2000/svg" class="mx-auto h-12 w-12 text-slate-300" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1"><path stroke-linecap="round" stroke-linejoin="round" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" /></svg>
                  <p class="text-slate-500 mt-2">No booking data for chart.</p>
                </div>
              </div>
            </section>
          </div>
        </div>
      </div>
    </div>
    
    <!-- Notification -->
    <transition name="slide-fade">
      <div v-if="notification.show" class="fixed top-5 right-5 z-50 max-w-sm w-full">
        <div 
          class="rounded-md shadow-lg p-4 flex items-start"
          :class="{ 'bg-green-500 text-white': notification.type === 'success', 'bg-red-500 text-white': notification.type === 'error' }"
        >
          <svg v-if="notification.type === 'success'" xmlns="http://www.w3.org/2000/svg" class="h-6 w-6 mr-3" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" /></svg>
          <svg v-else xmlns="http://www.w3.org/2000/svg" class="h-6 w-6 mr-3" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" /></svg>
          <p class="flex-1 text-sm font-medium">{{ notification.message }}</p>
          <button @click="notification.show = false" class="ml-4 -mt-1 -mr-1 text-xl leading-none">&times;</button>
        </div>
      </div>
    </transition>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, reactive } from 'vue';
import { useStore } from 'vuex';
import DoughnutChart from '@/components/DoughnutChart.vue';
import BarChart from '@/components/BarChart.vue';

// --- State Management ---
const store = useStore();
const isLoading = ref(true);
const user = computed(() => store.getters.getUser);
const isAdmin = computed(() => user.value?.is_admin);

// --- Local Component State ---
const userBookings = ref([]);
const adminRevenueData = ref(null);
const adminAvailabilityData = ref(null);
const userBookingChartData = ref(null);

const notification = reactive({
  show: false,
  message: '',
  type: 'success'
});

// --- Computed Properties for UI ---
const activeBookings = computed(() => userBookings.value.filter(b => b.end_time === 'Active'));
const releasedBookings = computed(() => userBookings.value.filter(b => b.end_time !== 'Active'));

// --- Helper Functions ---
const notify = (message, type = 'success', duration = 3000) => {
  notification.message = message;
  notification.type = type;
  notification.show = true;
  setTimeout(() => {
    notification.show = false;
  }, duration);
};

const formatDate = (dateStr) => {
  if (!dateStr || dateStr === 'Active') return 'N/A';
  return new Date(dateStr).toLocaleString('en-IN', {
    day: 'numeric',
    month: 'short',
    hour: 'numeric',
    minute: '2-digit',
    hour12: true
  });
};

const getBookingDuration = (startTime) => {
  if (!startTime) return 'N/A';
  const start = new Date(startTime);
  const now = new Date();
  const diffMs = now - start;
  const diffHours = Math.floor(diffMs / 3600000);
  const diffMins = Math.round((diffMs % 3600000) / 60000);
  if (diffHours > 0) return `${diffHours}h ${diffMins}m`;
  return `${diffMins}m`;
};

// --- Data Loading Functions ---
const loadUserBookings = async () => {
  if (!user.value?.id) return;
  try {
    await store.dispatch('fetchReservations', user.value.id);
    const bookings = store.getters.userReservations || [];
    userBookings.value = Array.isArray(bookings) ? bookings.sort((a,b) => new Date(b.start_time) - new Date(a.start_time)) : [];

    const lotCounts = {};
    userBookings.value.forEach(b => {
      lotCounts[b.lot_name] = (lotCounts[b.lot_name] || 0) + 1;
    });

    userBookingChartData.value = {
      labels: Object.keys(lotCounts),
      datasets: [{
        label: 'Bookings',
        data: Object.values(lotCounts),
        backgroundColor: '#38bdf8',
        borderRadius: 4,
      }]
    };
  } catch (err) {
    console.error('Error fetching reservations:', err);
    notify('Could not load your bookings.', 'error');
    userBookings.value = [];
  }
};

const loadAdminDashboard = async () => {
  await store.dispatch('fetchAdminSummary');
  const summary = store.getters.adminSummary || [];

  adminRevenueData.value = {
    labels: summary.map(l => l.lot_name),
    datasets: [{
      label: 'Revenue (₹)',
      data: summary.map(l => l.total_revenue),
      backgroundColor: ['#4f46e5', '#3b82f6', '#0ea5e9', '#14b8a6', '#f97316'],
      borderColor: '#fff',
      borderWidth: 4,
    }]
  };

  adminAvailabilityData.value = {
    labels: summary.map(l => l.lot_name),
    datasets: [
      {
        label: 'Available',
        data: summary.map(l => l.available),
        backgroundColor: '#22c55e',
        borderRadius: 4,
      },
      {
        label: 'Occupied',
        data: summary.map(l => l.occupied),
        backgroundColor: '#f59e0b',
        borderRadius: 4,
      }
    ]
  };
};

// --- Actions ---
const releaseBooking = async (reservationId) => {
  try {
    await store.dispatch('releaseSpot', reservationId);
    notify('Spot released successfully!', 'success');
    await loadUserBookings(); // Refresh data
  } catch (err) {
    notify('Failed to release spot. Please try again.', 'error');
  }
};

// --- Lifecycle Hook ---
onMounted(async () => {
  isLoading.value = true;
  try {
    if (!user.value?.id) {
        notify('User not found. Please log in again.', 'error');
        return;
    };

    if (isAdmin.value) {
      await loadAdminDashboard();
    } else {
      await loadUserBookings();
    }
  } catch (error) {
     console.error("Dashboard loading error:", error);
     notify('An error occurred while loading the dashboard.', 'error');
  } finally {
    isLoading.value = false;
  }
});
</script>

<style scoped>
/* For the notification transition */
.slide-fade-enter-active {
  transition: all 0.3s ease-out;
}
.slide-fade-leave-active {
  transition: all 0.4s cubic-bezier(1, 0.5, 0.8, 1);
}
.slide-fade-enter-from,
.slide-fade-leave-to {
  transform: translateY(-20px) scale(0.95);
  opacity: 0;
}
</style>