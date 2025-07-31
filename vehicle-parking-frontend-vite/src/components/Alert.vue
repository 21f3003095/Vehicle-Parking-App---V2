<template>
  <transition name="fade">
    <div
      v-if="visible"
      :class="[
        'fixed top-5 left-1/2 transform -translate-x-1/2 px-4 py-3 rounded shadow-lg text-sm max-w-md z-50',
        typeClass
      ]"
      role="alert"
    >
      <span class="font-semibold mr-2">{{ title }}</span>{{ message }}
    </div>
  </transition>
</template>

<script setup>
import { ref, watch, onMounted } from 'vue'

// Props
defineProps({
  type: { type: String, default: 'info' },       // info | success | error | warning
  title: { type: String, default: '' },
  message: { type: String, required: true },
  duration: { type: Number, default: 3000 }       // auto dismiss after ms
})

// State
const visible = ref(true)

// Auto-hide after duration
onMounted(() => {
  setTimeout(() => {
    visible.value = false
  }, duration)
})

// Computed class based on type
const typeClass = {
  info: 'bg-blue-100 text-blue-800 border border-blue-300',
  success: 'bg-green-100 text-green-800 border border-green-300',
  error: 'bg-red-100 text-red-800 border border-red-300',
  warning: 'bg-yellow-100 text-yellow-800 border border-yellow-300'
}[__props.type] || 'bg-gray-100 text-gray-800 border border-gray-300'
</script>

<style scoped>
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.4s;
}
.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>
