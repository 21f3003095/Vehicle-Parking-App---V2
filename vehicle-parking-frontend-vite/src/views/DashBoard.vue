<template>
  <div class="container mt-5">
    <h2 class="mb-4 text-center">Available Parking Lots</h2>
    <div class="row">
      <div v-for="lot in lots" :key="lot.id" class="col-md-4 mb-4">
        <ParkingLotCard :lot="lot" @reserve="handleReserve" />
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, computed } from 'vue'
import { useStore } from 'vuex'
import ParkingLotCard from '@/components/ParkingLotCard.vue'
import { useRouter } from 'vue-router'

const store = useStore()
const router = useRouter()

onMounted(() => {
  store.dispatch('fetchParkingLots')
})

const lots = computed(() => store.getters.availableLots)

const handleReserve = (lotId) => {
  router.push(`/book/${lotId}`)
}
</script>
