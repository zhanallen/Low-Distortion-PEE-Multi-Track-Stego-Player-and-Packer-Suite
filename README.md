# DE 專題簡報（Slidev）

這個 `slides` 分支只放專題簡報，與 `main` 的程式碼完全分開，**不會合併進 main**。
推送到本分支後，GitHub Actions 會自動打包並部署到 <https://de.qgaqua.com>。

> 📘 完整的協作流程與風格規範請看 **[GUIDE.md](GUIDE.md)**（改簡報前請先讀過一次）。

## 第一次使用

需要 Node.js 20 以上。

```bash
git clone -b slides --single-branch https://github.com/zhanallen/Low-Distortion-PEE-Multi-Track-Stego-Player-and-Packer-Suite.git de-slides
cd de-slides
corepack enable        # 啟用 pnpm（版本由 package.json 指定）
pnpm install
pnpm dev               # 開啟 http://localhost:3031 即時預覽
```

## 日常修改

```bash
git pull               # 先拉最新版，減少衝突
# 編輯 slides.md，在 pnpm dev 的頁面確認效果
git add -A
git commit -m "slides: 修改第 N 頁 ..."
git push               # 推送後約 1～2 分鐘，de.qgaqua.com 自動更新
```

- 每頁的講稿寫在該頁最後一個 `<!-- -->` 註解裡；網站是公開的，講稿也看得到。
- 大家同時改簡報時，盡量分頁負責，push 前先 `git pull`。
- 部署進度可在 GitHub 的 **Actions** 分頁查看。

## 檔案說明

| 路徑 | 用途 |
| --- | --- |
| `slides.md` | 全部投影片內容與講稿 |
| `components/` | 自製元件（PixelArt、CountUp、Stage 等） |
| `styles/index.css` | Warm Retro Pixel 主題樣式 |
| `public/` | 字型與 `CNAME`（自訂網域） |
| `serve.mjs` | 本機靜態伺服器（`pnpm build` 後 `pnpm serve`），不用 Pages 時的備案 |
| `.github/workflows/deploy.yml` | 自動部署設定 |
| `GUIDE.md` | 協作操作說明與風格規範 |
