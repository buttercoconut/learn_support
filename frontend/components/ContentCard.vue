<template>
  <div class="content-card">
    <img :src="content.image" alt="content title" class="content-image" />
    <h3>{{ content.title }}</h3>
    <p>{{ content.description }}</p>
    <button @click="openContent">Start</button>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from '../axios'

const props = defineProps({
  contentId: { type: Number, required: true }
})

const content = ref({ title: '', description: '', image: '' })

const fetchContent = async () => {
  try {
    const response = await axios.get(`/content/${props.contentId}`)
    content.value = response.data
  } catch (error) {
    console.error('Error fetching content:', error)
  }
}

const openContent = () => {
  // Navigate to content page or open modal
  console.log('Open content', content.value.id)
}

onMounted(fetchContent)
</script>

<style scoped>
.content-card {
  border: 1px solid #ccc;
  padding: 16px;
  border-radius: 8px;
  text-align: center;
}
.content-image {
  width: 100%;
  height: auto;
  border-radius: 4px;
}
</style>
