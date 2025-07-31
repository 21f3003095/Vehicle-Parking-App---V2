<template>
  <div
    class="modal-mask fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 h-screen"
    @click.self="closeModal"
  >
    <div class="modal-container bg-gray-100 rounded-xl shadow-xl max-w-6xl w-full max-h-screen overflow-y-auto">
      <!-- Card Header -->
      <div class="bg-white rounded-t-xl px-6 py-4 border-b border-gray-200 flex justify-between items-center">
        <h2 class="text-2xl font-semibold text-gray-800">Registered Users</h2>
      </div>

      <!-- Card Content with Table -->
      <div class="bg-white rounded-b-xl px-6 py-4 overflow-x-auto max-h-[70vh] overflow-y-auto">
        <table class="min-w-full table-auto border border-gray-200 text-sm text-gray-700">
          <thead class="bg-gray-50 text-left sticky top-0 z-10">
            <tr>
              <th class="px-4 py-2 border-b">ID</th>
              <th class="px-4 py-2 border-b">Username</th>
              <th class="px-4 py-2 border-b">Email</th>
              <th class="px-4 py-2 border-b">Address</th>
              <th class="px-4 py-2 border-b">Pincode</th>
              <th class="px-4 py-2 border-b">Role</th>
            </tr>
          </thead>
          <tbody>
            <tr
              v-for="user in allUsers"
              :key="user.id"
              class="hover:bg-gray-50 transition"
            >
              <td class="px-4 py-2 border-b">{{ user.id }}</td>
              <td class="px-4 py-2 border-b font-medium text-gray-900">{{ user.username }}</td>
              <td class="px-4 py-2 border-b">{{ user.email }}</td>
              <td class="px-4 py-2 border-b">{{ user.address }}</td>
              <td class="px-4 py-2 border-b">{{ user.pin_code }}</td>
              <td class="px-4 py-2 border-b">
                <span
                  :class="user.is_admin ? 'text-red-600 font-semibold' : 'text-green-600'"
                >
                  {{ user.is_admin ? 'Admin' : 'User' }}
                </span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>


<script setup>
import { computed, onMounted } from 'vue'
import { useStore } from 'vuex'

const emit = defineEmits(['close'])
const store = useStore()

const allUsers = computed(() => store.getters.allUsers)

onMounted(async () => {
  if (!allUsers.value.length) {
    await store.dispatch('fetchUsers')
  }
})

const closeModal = () => emit('close')
</script>

<style scoped>
.modal-mask {
  backdrop-filter: blur(3px);
}
</style>
