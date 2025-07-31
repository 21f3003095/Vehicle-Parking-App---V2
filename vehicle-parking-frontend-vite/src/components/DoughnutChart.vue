<template>
  <div>
    <canvas ref="canvas"></canvas>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { Chart, DoughnutController, ArcElement, Tooltip, Legend } from 'chart.js'

Chart.register(DoughnutController, ArcElement, Tooltip, Legend)

const props = defineProps({
  data: Object
})

const canvas = ref(null)

onMounted(() => {
  new Chart(canvas.value, {
    type: 'doughnut',
    data: props.data,
    options: {
      responsive: true,
      plugins: {
        legend: { position: 'right' }
      }
    }
  })
})
</script>
