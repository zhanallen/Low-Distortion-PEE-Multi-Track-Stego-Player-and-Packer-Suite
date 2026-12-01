<script setup lang="ts">
import { useIsSlideActive } from '@slidev/client'

// 只有目前播放中的頁面會加上 .live，讓進場動畫每次進入該頁都重新播放
const isActive = useIsSlideActive()
</script>

<template>
  <div class="stage" :class="{ live: isActive }">
    <slot />
  </div>
</template>

<style scoped>
.stage { position: relative; width: 100%; height: 100%; }
</style>
