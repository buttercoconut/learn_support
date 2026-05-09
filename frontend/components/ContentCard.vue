<template>
  <div class="content-card">
    <h3>{{ content.title }}</h3>
    <p>{{ content.description }}</p>
    <button @click="openDetail">View</button>
  </div>
</template>

<script setup>
import { defineProps } from 'vue'
const props = defineProps({
  content: {
    type: Object,
    required: true
  }
})

function openDetail() {
  // placeholder for navigation
  console.log('Open', props.content.id)
}
</script>

<style scoped>
.content-card {
  border: 1px solid #ccc;
  padding: 1rem;
  border-radius: 8px;
  margin: 0.5rem;
}
</style>
