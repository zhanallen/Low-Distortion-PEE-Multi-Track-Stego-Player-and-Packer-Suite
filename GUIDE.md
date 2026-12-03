# 簡報協作與風格指南

> 適用對象：一起編修「DE 專題簡報」的所有組員
> 簡報網址：<https://de.qgaqua.com>　｜　原始檔：GitHub repo 的 `slides` 分支

這份文件分成兩部分：

- **上半部：協作操作**：怎麼裝環境、怎麼改、怎麼上線、怎麼避免互相蓋掉。
- **下半部：風格規範**：顏色、字型、元件、動畫和寫法慣例，讓每個人改出來的頁面看起來像同一份簡報。

---

## Part 1　協作操作說明

### 1.1 整體運作方式

```
組員電腦                      GitHub（slides 分支）            GitHub Pages
編輯 slides.md ──git push──▶  有新提交 ──自動觸發 Actions──▶  打包並部署到 de.qgaqua.com
  ▲  pnpm dev 即時預覽                                        （約 1～2 分鐘）
```

- `slides` 分支只放簡報，與 `main` 的程式碼完全分開，**永遠不合併進 main**，也不需要發 PR。
- 推送到 `slides` 就等於發布。推上去前，請先在本機預覽確認沒問題。
- 網站和 repo 都是公開的：**講稿（備註）與 HTML 註解也看得到**，請不要寫入帳號、密碼或其他私人資訊。

### 1.2 第一次設定

| 需要 | 版本 / 說明 |
| --- | --- |
| Git | 任一新版即可；需有本 repo 的寫入權限（請 repo 擁有者把你加為 Collaborator） |
| Node.js | 20 以上（建議 24） |
| pnpm | 由 `package.json` 的 `packageManager` 鎖定為 `pnpm@12.23.0`，用 corepack 啟用即可，不用自己挑版本 |
| 編輯器 | 建議 VS Code，並安裝擴充套件「Slidev」 |

```bash
git clone -b slides --single-branch https://github.com/zhanallen/Low-Distortion-PEE-Multi-Track-Stego-Player-and-Packer-Suite.git de-slides
cd de-slides
corepack enable
pnpm install
pnpm dev
```

`pnpm dev` 會開啟 <http://localhost:3031>，存檔後畫面會即時更新。常用網址如下：

| 網址 | 用途 |
| --- | --- |
| `http://localhost:3031/` | 一般播放 |
| `http://localhost:3031/presenter` | 講者模式（看得到講稿、下一頁、計時器） |
| `http://localhost:3031/overview` | 全部頁面總覽，可直接編輯講稿 |

> 在 PowerShell 遇到 `pnpm` 找不到時，可以改用 `node node_modules/@slidev/cli/bin/slidev.mjs --port 3031 --open`，打包則用 `... slidev.mjs build`。

### 1.3 日常修改流程

1. **開工前先同步**：`git pull`
2. **在群組說一聲**：「我在改第 N 頁」。`slides.md` 是單一檔案，兩個人同時改同一頁最容易衝突。
3. **編輯與預覽**：改 `slides.md`，在 `pnpm dev` 的頁面逐一按下每個點擊步驟，確認動畫和文字都正確。
4. **提交**：
   ```bash
   git add -A
   git commit -m "slides: 第 08 頁 改為三張驗證卡片"
   ```
5. **推送前再同步一次**：`git pull --rebase`，再執行 `git push`。
6. **確認上線**：到 GitHub 的 **Actions** 分頁，看「Deploy slides」是否出現綠色勾勾，再到 de.qgaqua.com 用 Ctrl+F5 強制重新整理。

**提交訊息格式**：`slides: 第 NN 頁 做了什麼`。改到全域樣式或元件時，請寫明檔名，例如 `slides: styles/index.css 調整 tag 字級`。

### 1.4 分工與避免衝突

- **以「頁」為單位分工**：每頁的 HTML、`<style>` 和講稿都集中在同一段，分頁負責就很少衝突。
- **共用檔案改動前先告知**：`styles/index.css`、`components/`、`global-top.vue` 和 `slides.md` 最上方的全域設定會影響所有頁面。
- **發生衝突時**：
  - `git pull` 出現 `CONFLICT`，打開 `slides.md`，搜尋 `<<<<<<<`。
  - 和該頁負責人確認要保留哪一版，刪掉衝突標記後依序執行 `git add slides.md`、`git rebase --continue`（或 `git commit`）、`git push`。
- **不要使用 `git push --force`**，它會蓋掉別人已經推上去的修改。
- 不確定時，先把自己的版本另存一份，再找人一起處理。

### 1.5 部署失敗或網站沒更新

| 狀況 | 處理方式 |
| --- | --- |
| Actions 出現紅色叉叉 | 點進去看失敗在哪一步。`pnpm build` 失敗多半是 `slides.md` 語法錯誤（標籤沒關、Vue 表達式寫錯），本機先跑 `pnpm build` 重現 |
| `pnpm install --frozen-lockfile` 失敗 | 有人改了 `package.json` 但沒有更新 `pnpm-lock.yaml`：本機執行 `pnpm install`，把 lockfile 一起提交 |
| 綠勾了但網站還是舊的 | 瀏覽器快取：Ctrl+F5，或用無痕視窗開 |
| 想重新部署但沒有新修改 | 打開最近一次的 Actions 紀錄，按右上角 **Re-run all jobs** |

### 1.6 不要做的事

- 不要把 `node_modules/`、`dist/` 加進版本控制（`.gitignore` 已經排除）。
- 不要刪除 `public/CNAME` 或 `.github/workflows/deploy.yml`，否則網址或自動部署會失效。
- 不要把 `pnpm dev` 的 3031 埠透過 Tunnel 或轉發公開給外部。開發伺服器內建可直接改檔的端點，只能在本機使用。
- 不要把這個分支合併進 `main`，也不要把 `main` 合併進來。

---

## Part 2　風格規範

本簡報沿用專案播放器的 **Warm Retro Pixel Tactile（暖色復古像素觸感）** 風格，與 `main` 分支的 `UI_STYLE_GUIDE.md`、`src/player_ui_theme.py` 使用同一套色票。

### 2.1 四條核心原則

1. **全部直角**：所有元素 `0px` 圓角（`styles/index.css` 已強制設定，不要另外加 `border-radius`）。
2. **2px 墨黑線框**：卡片、標籤、進度條一律 `2px solid var(--ink)`。
3. **零漸層、零模糊**：不用漸層、毛玻璃、柔和陰影或光暈；層次只靠「實色色塊＋線框＋硬邊陰影」。
4. **硬邊偏移陰影**：`box-shadow: 4px 4px 0 0 var(--ink)`（`--shadow`），強調用 6px（`--shadow-lg`）。

### 2.2 色票（請一律使用 CSS 變數，不要直接寫 Hex）

| 變數 | Hex | 用途 |
| --- | --- | --- |
| `--cream` | `#F5EFE2` | 畫布、一般卡片底色 |
| `--sand` | `#EAE2D0` | 次級卡片、未填滿的進度條、標籤底色 |
| `--sand-hover` / `--sand-pressed` | `#DFD5BF` / `#D4C8AE` | 較深的沙色層次 |
| `--video` | `#1A1715` | 影片畫框背景 |
| `--console` | `#1F1B18` | 終端機區塊背景 |
| `--ink` | `#231E1A` | 主要文字、所有線框與陰影 |
| `--ink-active` | `#26211D` | 深色標籤 `.tag.dark` |
| `--ink-soft` | `#4A423A` | 次要說明文字 |
| `--ink-muted` | `#7C7367` | 註腳、軸標、輔助說明 |
| `--ink-dash` | `#6E665C` | 虛線框（未就緒、鎖定狀態） |
| `--terra` | `#A34E32` | **主強調色**：頂欄、頁碼、重點數字、已前進進度、警示 |
| `--terra-hover` / `--terra-pressed` | `#B55A3C` / `#8C4027` | 赤陶紅的亮 / 暗變化 |
| `--terra-shadow` | `#B96446` | 深色標籤的偏移陰影 |
| `--terra-buffer` | `#D1AE99` | 預載、對照組（例如傳統方法的長條） |
| `--sage` | `#9BB58E` | **正向色**：完成、安全、可逆、本系統方法 |
| `--sage-hover` / `--sage-pressed` | `#A8C19B` / `#8AA47D` | 鼠尾草綠的亮 / 暗變化 |
| `--on-dark` / `--on-dark-muted` | `#F5EFE2` / `#CFC5B4` | 深色或赤陶底上的文字 |

**配色語意**（全份簡報一致）：

- 赤陶紅 = 重點 / 進行中 / 風險
- 鼠尾草綠 = 成功 / 安全 / 本系統
- 淡赤陶杏 = 對照組 / 預載
- 沙色 = 中性 / 未發生

同一頁的強調色最多用兩種。

### 2.3 字型

| 變數 | 字型 | 用在哪裡 |
| --- | --- | --- |
| `--font-body` | **Cubic 11**（俐方體 11 號，中文點陣） | 所有內文、標題、**所有數字** |
| `--font-display` | **Pixelify Sans**（英文像素字） | 只用在英文裝飾字：封面英文標題、THANK YOU、卡片表頭等，加上 `.display` 類別 |

> ⚠️ **數字不要用 Pixelify Sans**：它的「2」很像「8」（實際發生過 SHA-256 看起來像 SHA-856）。凡是數據、頁碼、dB 值，都請用 `--font-body`。

字級參考（畫布寬 1120px）：

| 文字 | 字級 |
| --- | --- |
| 頁標題 | 30px（已由 `.px-title` 設定） |
| 內文 | 15～20px |
| 註腳 | 12～13px |
| 重點大數字 | 44～56px |

### 2.4 版面

- 畫布 **1120 × 630（16:9）**，內距上 56 / 左右 56 / 下 32 px。
- 頂部 30px 赤陶紅頂欄由 `global-top.vue` 自動顯示，內容是「LOW-DISTORTION PEE STEGO SUITE」和頁碼。封面不顯示，其餘頁從 01 起算。
- 每頁標題固定用以下格式，編號兩位數，要和頂欄頁碼一致：
  ```html
  <div class="px-title"><span class="no">08</span><h1>驗證結果</h1></div>
  ```
- **一頁只講一個重點**。元素越少越好，說明文字盡量濃縮成短句，細節放在講稿裡。

### 2.5 共用樣式類別（定義在 `styles/index.css`）

| 類別 | 效果 |
| --- | --- |
| `.card` | 米白底、2px 墨框、4px 硬邊陰影的卡片 |
| `.card.sand` | 沙色底的卡片 |
| `.card.double` | 雙線框（外圈再一道框，用於封面、片尾） |
| `.card-head` | 卡片表頭列（沙色底、底線、大寫英文） |
| `.tag` | 小標籤，可加上 `.terra` / `.sage` / `.cream` / `.dark` 變色，`.lg` 放大 |
| `.muted` / `.soft` | 淺色 / 次要文字色 |
| `.terra-t` / `.sage-t` | 赤陶 / 鼠尾草綠文字 |
| `.display` | 切換成 Pixelify Sans（只限英文） |
| `.term` | 終端機樣式區塊（搭配 `.bar`、`.body`、`.ok`、`.warn`、`.dim`） |
| `.caret` | 後面接一個閃爍游標 █ |

> 頁面內 `<style>` 寫的樣式**只對該頁有效**。好幾頁都要用的樣式請搬進 `styles/index.css`。

### 2.6 動畫規範

**一律用 `steps()` 步進，不用平滑補間**。這是像素風格的關鍵，看起來像老遊戲一格一格跳。

| 用法 | 說明 |
| --- | --- |
| `.st` / `.st-fast` | 依 `$clicks` 切換狀態時的步進過場（0.45s steps(6) / 0.25s steps(4)） |
| `.in-pop` / `.in-rise` | 進入該頁時播放的彈出 / 上升動畫，需包在 `<Stage>` 內；`.d1`～`.d6` 依序延遲 0.15～0.9 秒 |
| `v-click="N"` | 第 N 次點擊時出現（已改成步進淡入） |
| `@keyframes` | 可直接使用 `px-blink`、`px-pop`、`px-rise`、`px-spin`、`px-bob`、`px-flash` |
| 換頁轉場 | 全域設定為 `pixel`（由左往右的像素擦入），不用另外設定 |

建議：

- 每頁點擊步驟 2～4 次為宜，每一步只讓一件事發生。
- 動畫是為了「跟著講稿一步步揭露」，不是裝飾。不要加無意義的持續晃動或跳動。
- 同一步有多個元素時，用 `transition-delay` 錯開 0.1～0.3 秒。

### 2.7 自製元件

| 元件 | 用途與常用參數 |
| --- | --- |
| `<Stage>` | 每頁最外層的容器，讓 `.in-pop` / `.in-rise` 在每次進入該頁時重播。**每一頁都要包** |
| `<PixelArt>` | 像素圖示。`name` 為圖示名；`size` 為每格像素大小（預設 4）；`colors` 覆寫色票，例如 `{ k: '#F5EFE2' }` 把黑換成米白；`rows` 可自訂字元地圖；`noise` 加雜點（0～1） |
| `<CountUp>` | 數字步進跳到目標值。`:to="179"`、`:run="$clicks >= 1"`（條件成立時開始）、`:steps`、`:decimals` |
| `<YPatch>` | 第 04 / 05 頁專用的 8×8 亮度像素格，資料在 `components/ydata.ts` |

`PixelArt` 內建的圖示名稱：

> `hand` `film` `hacker` `globe` `shield` `scissors` `gear` `check` `cross` `bang` `note` `scene` `swap` `arrowR` `arrowL` `arrow` `arrowDown` `ball` `parcel` `play`

要新增圖示，在 `components/sprites.ts` 的 `SPRITES` 加一組字元地圖即可：
- 每個字元代表一種顏色：`k` 墨黑、`c` 米白、`s` 沙、`t` 赤陶、`g` 鼠尾草綠……完整對照見檔案開頭的 `PALETTE`。
- `.` 代表透明。

### 2.8 單頁寫法範本

```md
---
clicks: 3
---

<!--
數據來源：src/test/video/xxx/xxx_log.txt（這段註解不會成為講稿）
-->

<Stage>
<div class="px-title"><span class="no">11</span><h1>頁面標題</h1></div>
<div class="s11" :class="{ a: $clicks >= 1, b: $clicks >= 2, c: $clicks >= 3 }">
  <div class="card box1">……</div>
</div>
</Stage>

<style>
.s11 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; }
.s11 .box1 { opacity: 0; transition: opacity .3s steps(3); }
.s11.a .box1 { opacity: 1; }
</style>

<!--
這裡是講稿：用口語寫，講者模式會顯示。一頁約 30～60 秒的份量。
-->
```

重點：

1. **`clicks:`** 寫在頁首，代表這頁要按幾次才換頁。用 `$clicks` 控制狀態時一定要寫。
2. **頁面根元素用 `.sNN`**（例如 `.s11`），所有樣式都以它開頭，避免影響其他頁。
3. **狀態類別**：用 `:class="{ a: $clicks >= 1 }"` 掛在根元素上，再用 CSS 決定各元素在什麼狀態出現。這比在每個元素上寫 `v-click` 更好控制連動。
4. **講稿必須是該頁「最後一個」HTML 註解**。前面的註解（如數據來源）不會出現在講者模式。
5. 需要 JavaScript 常數時，可在頁內加 `<script setup>`（參考第 07 頁）。

### 2.9 內容與數據原則

- **只放實測、可追溯的數據**。數字來源請寫在頁首註解，標明 repo 內的 log 檔路徑。
- **PSNR 一律「先平均 MSE 再換算」**（MSE-first），不可拿逐幀 PSNR 直接平均。
- 和其他方法比較時，要寫清楚比較條件，例如「滿載時的嵌入幀」，避免誤導。
- 標題用「主張句」，例如「逆向還原：所有像素都 100% 復原」，讓觀眾只看標題也知道這頁的結論。
- 中英混排時，英文術語保留原文，例如 PSNR、LSB、skip-map、Chunk。HTML 已設定禁止瀏覽器自動翻譯。

### 2.10 常見地雷

| 地雷 | 說明 |
| --- | --- |
| **類別名被 UnoCSS 當成工具類** | Slidev 內建 UnoCSS，`ms1`、`mt2`、`p4`、`w10` 這類短名稱會被解讀成 margin、padding、width 而跑版（實際發生過 `ms1` 讓里程碑偏移 4px）。自訂類別請用有意義的英文名或加頁碼前綴，例如 `.s10-pin-a` |
| 數字看錯 | 見 2.3，數字不要用 `.display` |
| 講稿沒出現 | 講稿不是最後一個註解，或寫在 `---` 分隔線之外 |
| `$clicks` 沒反應 | 頁首忘了寫 `clicks: N` |
| 新加的頁碼和頂欄不一致 | 插入或刪除頁面後，記得把後面每頁 `.px-title .no` 的編號一起改 |
| 推送時看到 `LF will be replaced by CRLF` | Windows 換行提示，可以忽略 |

---

## 附錄　檔案結構

| 路徑 | 內容 |
| --- | --- |
| `slides.md` | 全部投影片、各頁樣式與講稿 |
| `styles/index.css` | 主題色票、字型、共用類別、動畫 |
| `components/` | `Stage`、`PixelArt`、`CountUp`、`YPatch`、像素圖 `sprites.ts`、亮度資料 `ydata.ts` |
| `global-top.vue` | 頂部赤陶紅頂欄與頁碼 |
| `index.html` | 額外的 `<head>` 設定（禁止自動翻譯） |
| `public/fonts/` | Cubic 11、Pixelify Sans 字型與授權 |
| `public/CNAME` | 自訂網域 de.qgaqua.com |
| `.github/workflows/deploy.yml` | 推送後自動部署到 GitHub Pages |
| `serve.mjs` | 本機靜態伺服器（`pnpm build` 後 `pnpm serve`），Pages 掛掉時的備案 |
| `README.md` | 快速上手 |
| `GUIDE.md` | 本文件 |
