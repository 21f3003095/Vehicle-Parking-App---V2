<template>
  <div class="min-h-screen py-6 px-4 bg-light">
    <div class="container mx-auto">
      <h1 class="text-3xl font-bold mb-8 text-center text-primary">Admin Dashboard</h1>

      <!-- Create New Lot -->
      <div class="card border-0 shadow-lg rounded-3 mb-6 p-4">
        <h2 class="text-xl font-semibold mb-4 text-secondary">Create Parking Lot</h2>
        <form @submit.prevent="createLot" class="row g-3 align-items-end">
          <div class="col-md-3">
            <label class="form-label">Name</label>
            <input v-model="form.name" class="form-control rounded-pill" placeholder="Lot name" required />
          </div>
          <div class="col-md-3">
            <label class="form-label">Address</label>
            <input v-model="form.address" class="form-control rounded-pill" placeholder="Address" required />
          </div>
          <div class="col-md-2">
            <label class="form-label">Pincode</label>
            <input v-model="form.pin_code" class="form-control rounded-pill" placeholder="Pincode" required />
          </div>
          <div class="col-md-2">
            <label class="form-label">₹/hour</label>
            <input type="number" v-model.number="form.price_per_hour" class="form-control rounded-pill" placeholder="₹/hr" required />
          </div>
          <div class="col-md-2">
            <label class="form-label">Spots</label>
            <input type="number" v-model.number="form.number_of_spots" class="form-control rounded-pill" placeholder="Spots" required />
          </div>
          <div class="col-12 text-end mt-3">
            <button type="submit" class="btn btn-success rounded-pill px-4">+ Add Lot</button>
          </div>
        </form>
      </div>

      <!-- Parking Lot Cards -->
      <div class="row">
        <div v-for="lot in summary" :key="lot.lot_id" class="col-md-6 col-lg-4 mb-5">
          <div class="card shadow-sm border-0 rounded-4 h-100">
            <div class="card-body">
              <h5 class="card-title fw-bold text-primary">{{ lot.lot_name }}</h5>
              <p class="text-muted small mb-3">Lot ID: {{ lot.lot_id }}</p>
              <div class="d-flex justify-content-between mb-2">
                <span><strong>Total:</strong> {{ lot.total_spots }}</span>
                <span><strong>Occupied:</strong> <span class="text-danger">{{ lot.occupied }}</span></span>
              </div>
              <div class="d-flex justify-content-between mb-2">
                <span><strong>Available:</strong> <span class="text-success">{{ lot.available }}</span></span>
                <span><strong>Revenue:</strong> ₹{{ lot.total_revenue?.toFixed(2) }}</span>
              </div>
            </div>
            <div class="card-footer bg-transparent border-0 text-end">
              <button class="btn btn-outline-primary btn-sm me-2" @click="editLot(lot)">Edit</button>
              <button class="btn btn-outline-danger btn-sm" @click="deleteLot(lot.lot_id)">Delete</button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Edit Modal -->
    <div v-if="showEditModal" class="custom-modal-overlay">
      <div class="custom-modal">
        <h5 class="mb-3">Edit Parking Lot</h5>
        <form @submit.prevent="updateLot">
          <div class="mb-3">
            <label class="form-label">Name</label>
            <input v-model="editForm.name" class="form-control" />
          </div>
          <div class="mb-3">
            <label class="form-label">Address</label>
            <input v-model="editForm.address" class="form-control" />
          </div>
          <div class="mb-3">
            <label class="form-label">Pincode</label>
            <input v-model="editForm.pin_code" class="form-control" />
          </div>
          <div class="mb-3">
            <label class="form-label">₹/hour</label>
            <input v-model.number="editForm.price_per_hour" class="form-control" />
          </div>
          <div class="mb-3">
            <label class="form-label">Spots</label>
            <input v-model.number="editForm.number_of_spots" class="form-control" />
          </div>
          <div class="d-flex justify-content-end gap-2">
            <button type="submit" class="btn btn-primary">Save</button>
            <button type="button" class="btn btn-secondary" @click="showEditModal = false">Cancel</button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { useStore } from 'vuex'

const store = useStore()
const summary = computed(() => store.getters.adminSummary || [])
const showEditModal = ref(false)

const form = reactive({
  name: '', address: '', pin_code: '', price_per_hour: '', number_of_spots: ''
})

const editForm = reactive({
  lot_id: '', name: '', address: '', pin_code: '', price_per_hour: '', number_of_spots: ''
})

const createLot = async () => {
  try {
    await store.dispatch('createParkingLot', { ...form })
    await store.dispatch('fetchAdminSummary')
    Object.keys(form).forEach(k => form[k] = '')
    alert('Lot created successfully.')
  } catch (err) {
    alert('Error creating lot.')
  }
}

const deleteLot = async (lotId) => {
  if (confirm('Are you sure you want to delete this parking lot?')) {
    try {
      await store.dispatch('deleteParkingLot', lotId)
      await store.dispatch('fetchAdminSummary')
    } catch (err) {
      alert('Error: Lot may have active bookings.')
    }
  }
}

const editLot = (lot) => {
  Object.assign(editForm, {
    lot_id: lot.lot_id,
    name: lot.lot_name,
    address: lot.address,
    pin_code: lot.pin_code,
    price_per_hour: lot.price_per_hour,
    number_of_spots: lot.total_spots
  })
  showEditModal.value = true
}

const updateLot = async () => {
  try {
    await store.dispatch('updateParkingLot', {
      lotId: editForm.lot_id,
      updatedData: {
        name: editForm.name,
        address: editForm.address,
        pin_code: editForm.pin_code,
        price_per_hour: editForm.price_per_hour,
        number_of_spots: editForm.number_of_spots
      }
    })
    await store.dispatch('fetchAdminSummary')
    showEditModal.value = false
    alert('Lot updated successfully.')
  } catch (err) {
    alert('Failed to update lot.')
  }
}

onMounted(() => {
  store.dispatch('fetchAdminSummary')
})
</script>

<style scoped>
h1, h2 {
  font-family: 'Segoe UI', sans-serif;
}
.card {
  transition: transform 0.2s ease;
}
.card:hover {
  transform: scale(1.01);
}

/* Modal Styles */
.custom-modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-color: rgba(0,0,0,0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1050;
}
.custom-modal {
  background: white;
  padding: 2rem;
  border-radius: 10px;
  max-width: 500px;
  width: 90%;
}
</style>
