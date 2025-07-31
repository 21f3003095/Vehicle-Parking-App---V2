<template>
  <nav class="navbar navbar-expand-lg navbar-dark bg-dark px-4">
    <div class="container-fluid">
      <!-- Brand -->
      <a class="navbar-brand" @click="goHome" style="cursor: pointer">ParkingApp</a>

      <!-- Centered Links -->
      <div class="collapse navbar-collapse justify-content-center" id="navbarItems">
        <ul class="navbar-nav mb-2 mb-lg-0">
          <li class="nav-item">
            <a class="nav-link" @click="goHome" style="cursor: pointer">Home</a>
          </li>
          <li class="nav-item" v-if="!isAdmin">
            <router-link to="/summary" class="nav-link">My Bookings</router-link>
          </li>
          <li class="nav-item" v-if="isAdmin">
            <router-link to="/summary" class="nav-link">Summary</router-link>
          </li>
          <li class="nav-item" v-if="isAdmin">
            <router-link to="/Users" class="nav-link">Users</router-link>
          </li>
          
        </ul>
      </div>

      <!-- Right Side -->
      <div class="d-flex align-items-center">
        <span class="text-white me-3">
          Hi, {{ user?.username || 'Guest' }}
        </span>
        <button class="btn btn-outline-light btn-sm" @click="logout">Logout</button>
      </div>
    </div>
  </nav>

  <!-- Users Modal -->
  <UserTable v-if="showUserModal" :users="store.getters.allUsers" @close="closeUserModal" />
</template>

<script setup>
import { useRouter } from 'vue-router'
import { useStore } from 'vuex'
import { ref, computed } from 'vue'
import UserTable from '@/components/UserTable.vue' // Make sure this path is correct

const router = useRouter()
const store = useStore()

const user = computed(() => store.getters.getUser)
const isAdmin = computed(() => store.getters.isAdmin)

const showUserModal = ref(false)

function logout() {
  store.commit('LOGOUT')
  router.push('/login')
}

function goHome() {
  if (isAdmin.value) {
    router.push('/admin/dashboard')
  } else {
    router.push('/dashboard')
  }
}

async function openUserModal() {
  await store.dispatch('fetchUsers')
  showUserModal.value = true
}

function closeUserModal() {
  showUserModal.value = false
}
</script>

<style scoped>
.modal-backdrop {
  opacity: 0.5;
}
</style>
