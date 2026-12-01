<script setup lang="ts">
import { computed } from 'vue'
import { PALETTE, SPRITES } from './sprites'

const props = withDefaults(defineProps<{
  name?: string
  rows?: string[]
  /** 原始字元地圖中每格的顯示尺寸（px）；細化後外框尺寸不變 */
  size?: number
  /** 覆寫色票，例如 { k: '#F5EFE2' } 可把墨黑換成米白 */
  colors?: Record<string, string>
  /** 0~1：以固定種子把部分像素換成雜色，用來示範 LSB 雜訊（作用在細化後的像素） */
  noise?: number
  /** Scale2x 細化次數；未指定時依 size 自動決定，讓顆粒維持在約 1.5~3px */
  refine?: number
}>(), { size: 4, noise: 0 })

const NOISE_CHARS = ['k', 't', 'g', 'c', 'h', 'b', 'm']

/** Scale2x（EPX）：解析度 ×2，沿用原色但把階梯斜邊補細，形狀不變 */
function scale2x(src: string[]): string[] {
  const H = src.length
  const W = Math.max(0, ...src.map(r => r.length))
  const at = (x: number, y: number) => {
    const xx = Math.min(W - 1, Math.max(0, x))
    const yy = Math.min(H - 1, Math.max(0, y))
    return src[yy][xx] ?? '.'
  }
  const out: string[] = []
  for (let y = 0; y < H; y++) {
    let r0 = ''
    let r1 = ''
    for (let x = 0; x < W; x++) {
      const p = at(x, y)
      const a = at(x, y - 1) // 上
      const b = at(x + 1, y) // 右
      const c = at(x - 1, y) // 左
      const d = at(x, y + 1) // 下
      r0 += (c === a && c !== d && a !== b) ? a : p
      r0 += (a === b && a !== c && b !== d) ? b : p
      r1 += (d === c && d !== b && c !== a) ? c : p
      r1 += (b === d && b !== a && d !== c) ? d : p
    }
    out.push(r0, r1)
  }
  return out
}

const base = computed(() => {
  const g = props.rows ?? SPRITES[props.name ?? ''] ?? []
  const W = Math.max(0, ...g.map(r => r.length))
  return g.map(r => r.padEnd(W, '.'))
})
const level = computed(() => props.refine ?? (props.size >= 6 ? 2 : props.size >= 4 ? 1 : 0))
const grid = computed(() => {
  let g = base.value
  for (let i = 0; i < level.value; i++) g = scale2x(g)
  return g
})
const pal = computed(() => ({ ...PALETTE, ...(props.colors ?? {}) }))
const baseW = computed(() => base.value[0]?.length ?? 0)
const baseH = computed(() => base.value.length)
const w = computed(() => grid.value[0]?.length ?? 0)
const h = computed(() => grid.value.length)

// 以水平連續同色區段合併成一個 rect，減少 DOM 節點
const runs = computed(() => {
  const out: { x: number, y: number, len: number, fill: string }[] = []
  let seed = 20261128
  const rand = () => {
    seed = (Math.imul(seed, 1103515245) + 12345) >>> 0
    return seed / 4294967296
  }
  grid.value.forEach((row, y) => {
    let cur: { x: number, y: number, len: number, fill: string } | null = null
    ;[...row].forEach((ch, x) => {
      let c = ch
      if (props.noise > 0 && ch !== '.' && rand() < props.noise)
        c = NOISE_CHARS[Math.floor(rand() * NOISE_CHARS.length)]
      const fill = pal.value[c]
      if (cur && fill === cur.fill && cur.x + cur.len === x) {
        cur.len++
      }
      else {
        if (cur) out.push(cur)
        cur = fill ? { x, y, len: 1, fill } : null
      }
    })
    if (cur) out.push(cur)
  })
  return out
})
</script>

<template>
  <svg
    class="pixel-art"
    :width="baseW * size"
    :height="baseH * size"
    :viewBox="`0 0 ${w} ${h}`"
    shape-rendering="crispEdges"
    aria-hidden="true"
  >
    <rect v-for="(r, i) in runs" :key="i" :x="r.x" :y="r.y" :width="r.len" height="1" :fill="r.fill" />
  </svg>
</template>

<style scoped>
.pixel-art { display: inline-block; vertical-align: middle; }
</style>
