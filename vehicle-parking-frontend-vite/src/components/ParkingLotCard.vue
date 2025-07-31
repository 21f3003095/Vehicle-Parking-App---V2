<template>
  <div class="card h-100 shadow-sm">
    <div class="card-body">
      <h5 class="card-title text-primary fw-bold">{{ lot.name }}</h5>
      <p class="text-muted small">{{ lot.address }}</p>
      <p>₹{{ lot.price_per_hour }} / hour</p>
      <p><strong>Available:</strong> <span class="text-success">{{ lot.available }}</span></p>
      <p><strong>Occupied:</strong> <span class="text-danger">{{ lot.occupied }}</span></p>

      <button class="btn btn-primary mt-3 w-100" @click="$emit('reserve', lot.id)">Reserve</button>
    </div>
  </div>
</template>

<script setup>
defineProps({ lot: Object })
</script>
