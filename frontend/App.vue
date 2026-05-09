<template>
  <div id="app">
    <h1>Learn Support Dashboard</h1>
    <ContentCard v-for="c in contents" :key="c.id" :content="c" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from './axios'
import ContentCard from './components/ContentCard.vue'

const contents = ref([])

onMounted(async () => {
  const res = await axios.get('/api/content/')
  contents.value = res.data
})
</script>

<style>
#app {
  font-family: Avenir, Helvetica, Arial, sans-serif;
  padding: 2rem;
}
</style>
