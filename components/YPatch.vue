<script setup lang="ts">
import { gray, PATCH_PX, PATCH_X, PATCH_Y, val } from './ydata'

// 疊在灰階縮圖上的 8×8 真實像素局部：第 05 頁放大時，這塊會剛好對齊數值格
const cells = Array.from({ length: 64 }, (_, i) => gray(val(Math.floor(i / 8), i % 8)))
</script>

<template>
  <div class="ypatch" :style="{ left: `${PATCH_X}px`, top: `${PATCH_Y}px`, gridTemplateColumns: `repeat(8, ${PATCH_PX}px)`, gridAutoRows: `${PATCH_PX}px` }">
    <i v-for="(bg, i) in cells" :key="i" :style="{ background: bg }" />
  </div>
</template>

<style scoped>
.ypatch { position: absolute; display: grid; }
.ypatch i { display: block; }
</style>
