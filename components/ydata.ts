// 第 04 / 05 頁共用的 Y 亮度局部資料（8×8 像素），確保放大前後像素值完全相同。
// 示範區塊位於第 2–3 列、第 4–5 行；數字依 src/pee_stego.py coltuc_embed_core_numba 計算：
//   x̂ = n + w − nw = 158 + 155 − 152 = 161,  p = x − x̂ = 162 − 161 = 1
//   p ∈ [−1, 1] → 嵌入 b = 1：P = 2p + b = 3,  d = P − p = 2
//   u_x = d//4 = 0, u_w = (d+1)//4 = 0, u_nw = (d+2)//4 = 1, u_n = (d+3)//4 = 1
//   X = 162, W = 155, NW = 152 + 1 = 153, N = 158 − 1 = 157
//   驗證：X − (N + W − NW) = 162 − (157 + 155 − 153) = 3 = P
export const DEMO = { nw: 152, n: 158, w: 155, x: 162 }
export const AFTER = { nw: 153, n: 157, w: 155, x: 162 }

/** 此局部在原圖（320×176 灰階縮圖）中的左上角座標，單位 px；每顆像素在原圖中為 2px */
export const PATCH_X = 72
export const PATCH_Y = 104
export const PATCH_PX = 2

function base(r: number, c: number) {
  return 148 + ((r * 7 + c * 13 + r * c * 3) % 19)
}

export function val(r: number, c: number, after = false) {
  const d = after ? AFTER : DEMO
  if (r === 2 && c === 4) return d.nw
  if (r === 2 && c === 5) return d.n
  if (r === 3 && c === 4) return d.w
  if (r === 3 && c === 5) return d.x
  return base(r, c)
}

export function gray(v: number) {
  return `rgb(${v},${v},${v})`
}
