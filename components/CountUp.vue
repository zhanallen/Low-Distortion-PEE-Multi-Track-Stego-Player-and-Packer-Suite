<script setup lang="ts">
import { onBeforeUnmount, ref, watch } from 'vue'

const props = withDefaults(defineProps<{
  to: number
  run?: boolean
  decimals?: number
  /** 毫秒 */
  duration?: number
  /** 步進格數：數字以像素感跳格前進 */
  steps?: number
}>(), { run: true, decimals: 0, duration: 1100, steps: 18 })

const shown = ref(0)
let timer: ReturnType<typeof setInterval> | undefined

function stop() {
  if (timer) clearInterval(timer)
  timer = undefined
}

function start() {
  stop()
  let i = 0
  shown.value = 0
  timer = setInterval(() => {
    i++
    shown.value = i >= props.steps ? props.to : (props.to * i) / props.steps
    if (i >= props.steps) stop()
  }, props.duration / props.steps)
}

watch(() => props.run, (v) => {
  if (v) start()
  else { stop(); shown.value = 0 }
}, { immediate: true })

onBeforeUnmount(stop)

const fmt = (n: number) => n.toLocaleString('en-US', {
  minimumFractionDigits: props.decimals,
  maximumFractionDigits: props.decimals,
})
</script>

<template>
  <span class="count">{{ fmt(shown) }}</span>
</template>

<style scoped>
.count { font-variant-numeric: tabular-nums; }
</style>
