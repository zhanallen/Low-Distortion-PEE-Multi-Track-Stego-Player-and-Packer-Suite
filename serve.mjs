// 靜態版簡報伺服器（無任何相依套件）
// 只提供 `slidev build` 產出的 dist/，沒有 MCP、編輯器等開發端點，適合經由 Cloudflare Tunnel 公開。
// 用法：node serve.mjs            （預設 127.0.0.1:3030）
//       PORT=4000 HOST=0.0.0.0 node serve.mjs
import { createReadStream, statSync } from 'node:fs'
import { createServer } from 'node:http'
import { extname, join, normalize, resolve, sep } from 'node:path'
import { fileURLToPath } from 'node:url'

const ROOT = resolve(fileURLToPath(new URL('.', import.meta.url)), 'dist')
const PORT = Number(process.env.PORT ?? 3030)
// Tunnel 與 cloudflared 在同一台電腦，只需聽本機；要給區網用可設 HOST=0.0.0.0
const HOST = process.env.HOST ?? '127.0.0.1'

const TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.gif': 'image/gif',
  '.webp': 'image/webp',
  '.ico': 'image/x-icon',
  '.ttf': 'font/ttf',
  '.woff': 'font/woff',
  '.woff2': 'font/woff2',
  '.txt': 'text/plain; charset=utf-8',
  '.pdf': 'application/pdf',
}

function fileAt(urlPath) {
  // 擋掉 ../ 路徑穿越：解析後必須仍位於 dist/ 之內
  const p = resolve(ROOT, `.${normalize(urlPath)}`)
  if (p !== ROOT && !p.startsWith(ROOT + sep)) return null
  try {
    const st = statSync(p)
    if (st.isDirectory()) return fileAt(join(urlPath, 'index.html'))
    return st.isFile() ? p : null
  }
  catch {
    return null
  }
}

function send(req, res, path, status = 200) {
  const ext = extname(path).toLowerCase()
  res.writeHead(status, {
    'Content-Type': TYPES[ext] ?? 'application/octet-stream',
    // 打包後的 assets 檔名帶雜湊，可長期快取；HTML 每次重新驗證
    'Cache-Control': path.includes(`${sep}assets${sep}`) ? 'public, max-age=31536000, immutable' : 'no-cache',
    'X-Content-Type-Options': 'nosniff',
  })
  if (req.method === 'HEAD') res.end()
  else createReadStream(path).pipe(res)
}

createServer((req, res) => {
  if (req.method !== 'GET' && req.method !== 'HEAD') {
    res.writeHead(405, { Allow: 'GET, HEAD' }).end()
    return
  }
  let urlPath
  try {
    urlPath = decodeURIComponent(new URL(req.url ?? '/', 'http://x').pathname)
  }
  catch {
    res.writeHead(400).end()
    return
  }
  const file = fileAt(urlPath)
  if (file) return send(req, res, file)
  // SPA 路由（/3、/presenter/…）找不到實體檔時回 index.html；帶副檔名的資源則回 404
  if (!extname(urlPath)) {
    const index = fileAt('/index.html')
    if (index) return send(req, res, index)
  }
  res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' }).end('Not found')
}).listen(PORT, HOST, () => {
  console.log(`Static slides: http://${HOST === '0.0.0.0' ? 'localhost' : HOST}:${PORT}/  (serving ${ROOT})`)
})
