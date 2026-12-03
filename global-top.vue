<script setup lang="ts">
import { computed } from 'vue'
import { useNav } from '@slidev/client'

const { currentPage, total, currentLayout } = useNav()
// 封面算第 0 頁且不顯示頁碼；其餘頁（含片尾）從 01 起算，與標題編號一致
const hidden = computed(() => currentLayout.value === 'cover')
const page = computed(() => currentPage.value - 1)
const count = computed(() => total.value - 1)
const pad = (n: number) => String(n).padStart(2, '0')
</script>

<template>
  <header v-if="!hidden" class="topbar">
    <span class="brand">LOW-DISTORTION PEE STEGO SUITE</span>
    <span class="mid">MULTI-TRACK · REVERSIBLE · PIXEL</span>
    <span class="page">{{ pad(page) }} / {{ pad(count) }}</span>
  </header>
</template>

<style scoped>
.topbar {
  position: absolute;
  top: 0; left: 0; right: 0;
  height: 30px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 16px;
  background: var(--terra);
  color: var(--on-dark);
  border-bottom: 2px solid var(--ink);
  font-family: var(--font-display);
  font-weight: 700;
  font-size: 13px;
  letter-spacing: 1.2px;
  z-index: 10;
}
.mid { color: var(--terra-buffer); font-size: 11px; }
/* 頁碼用 Cubic 11：Pixelify Sans 小字級的「2」容易被看成「8」 */
.page { background: var(--ink); padding: 1px 8px; font-family: var(--font-body); font-size: 14px; letter-spacing: 1px; }
</style>
