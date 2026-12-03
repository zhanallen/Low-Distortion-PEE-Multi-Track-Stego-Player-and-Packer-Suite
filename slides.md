---
theme: default
title: Low-Distortion PEE Multi-Track Stego Player & Packer Suite
info: |
  多音軌影片可逆像素隱寫系統 — 系統亮點簡報（不含實機 Demo 段落）
colorSchema: light
aspectRatio: 16/9
canvasWidth: 1120
transition: pixel
fonts:
  provider: none
  sans: Cubic 11
  mono: Cubic 11
htmlAttrs:
  lang: zh-Hant
  translate: "no"
layout: cover
---

<Stage>
<div class="cover">
  <div class="tracks-deco">
    <i v-for="n in 22" :key="n" class="in-pop" :class="n % 3 === 0 ? 'g' : (n % 3 === 1 ? 't' : 'k')" :style="{ animationDelay: (n * 0.04) + 's' }" />
  </div>
  <div class="card double frame in-rise d2">
    <div class="eyebrow display">PROJECT · REVERSIBLE DATA HIDING</div>
    <h1 class="display">Low-Distortion PEE Multi-Track<br>Stego Player &amp; Packer Suite</h1>
    <p class="zh">基於無損預測誤差擴張之多音軌影音隱寫系統</p>
    <div class="people">
      <p><span class="role">指導教授</span>李哲瑋</p>
      <p><span class="role">組員</span>李集雋 · 詹皓宇 · 陳宗佑</p>
    </div>
  </div>
  <div class="tracks-deco bottom">
    <i v-for="n in 22" :key="n" class="in-pop" :class="n % 3 === 0 ? 't' : (n % 3 === 1 ? 'k' : 'g')" :style="{ animationDelay: (0.5 + n * 0.04) + 's' }" />
  </div>
</div>
</Stage>

<style>
.cover { height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 26px; }
.tracks-deco { display: flex; gap: 6px; }
.tracks-deco i { width: 22px; height: 14px; border: 2px solid var(--ink); display: block; }
.tracks-deco i.t { background: var(--terra); }
.tracks-deco i.g { background: var(--sage); }
.tracks-deco i.k { background: var(--ink); }
.cover .frame { padding: 34px 54px 30px; text-align: center; background: var(--cream); box-shadow: var(--shadow-lg); }
.cover .eyebrow { font-size: 14px; letter-spacing: 2px; color: var(--terra); margin-bottom: 14px; }
.cover h1 { font-size: 46px !important; line-height: 1.15 !important; color: var(--ink); }
.cover .zh { font-size: 26px; color: var(--ink); margin-top: 18px !important; letter-spacing: 1px; }
.cover { gap: 20px; }
.cover .frame { padding-top: 28px; padding-bottom: 24px; }
.cover .people { margin-top: 26px; padding-top: 18px; border-top: 2px dashed var(--ink-dash); display: flex; justify-content: center; gap: 36px; font-size: 17px; color: var(--ink-soft); }
.cover .people p { display: flex; align-items: center; }
.cover .role { display: inline-block; font-size: 13px; color: var(--on-dark); background: var(--ink-active); border: 2px solid var(--ink); padding: 1px 8px; margin-right: 10px; }
</style>

<!--
（開場）DE Multi-Track Stego Player & Packer Suite：多音軌影片可逆像素隱寫系統。
-->

---
clicks: 4
---

<Stage>
<div class="px-title"><span class="no">01</span><h1>傳統多音軌封裝：一拆就破</h1></div>
<div class="s1" :class="{ sel: $clicks >= 1, zoom: $clicks >= 2, steal: $clicks >= 3, fake: $clicks >= 4 }">
  <div class="folder card st">
    <div class="win-bar"><span>VIDEOS</span><i>■■■</i></div>
    <div class="addr">C:\專案\發表影片\</div>
    <div class="files">
      <div v-for="f in ['A', 'B', 'C', 'D', 'E', 'F']" :key="f" class="file" :class="{ b: f === 'B' }">
        <PixelArt name="film" :size="5" />
        <span>{{ f }}.mp4</span>
      </div>
    </div>
    <div class="status">6 個項目 · 每部影片都內含多國配音軌</div>
  </div>
  <div class="box card st">
    <div class="card-head">B.mp4 · MP4 容器結構</div>
    <div class="sec">moov · 軌道索引</div>
    <div class="tracks">
      <div class="trk v"><span class="lab">V0 · 視訊軌</span><div class="cells"><i v-for="n in 26" :key="n" /></div></div>
      <div class="trk t"><span class="lab">A1 · 中文</span><div class="cells"><i v-for="n in 26" :key="n" /></div></div>
      <div class="slot">
        <div class="trk g real st"><span class="lab">A2 · 日本語</span><div class="cells"><i v-for="n in 26" :key="n" /></div></div>
        <div class="trk h fk st"><span class="lab">A2 · 假音軌</span><div class="cells"><i v-for="n in 26" :key="n" /></div></div>
      </div>
      <div class="trk t"><span class="lab">A3 · English</span><div class="cells"><i v-for="n in 26" :key="n" /></div></div>
      <div class="trk g"><span class="lab">A4 · 한국어</span><div class="cells"><i v-for="n in 26" :key="n" /></div></div>
    </div>
    <div class="sec">mdat · 影音資料交錯存放</div>
    <div class="mdat"><i v-for="(c, i) in 'vvabcd'.repeat(5).split('')" :key="i" :class="c" /></div>
  </div>
  <div class="thief">
    <PixelArt name="thief1" :size="7" class="f1" />
    <PixelArt name="thief2" :size="7" class="f2" />
  </div>
  <div class="bubble st-fast">嘿嘿，音軌到手！
  </div>
  <div class="leak tag dark st-fast">偷走日語音軌 → 機密外洩</div>
  <div class="warn tag terra lg st-fast"><PixelArt name="bang" :size="3" :colors="{ k: '#F5EFE2' }" />塞入假音軌 → 錯誤訊息散播</div>
</div>
<div class="s1-foot st-fast" :class="{ on: $clicks >= 4 }">
  <span class="tag cream">各國配音直接打包在封裝結構裡</span>
  <span class="tag cream">一般工具即可抽離 / 替換音軌</span>
</div>
</Stage>

<style>
.s1 { position: relative; height: 410px; }
/* ---- 資料夾視窗 ---- */
.s1 .folder { position: absolute; left: 144px; top: 30px; width: 720px; transform-origin: 185px 110px; }
.s1.zoom .folder { transform: scale(2.4); opacity: 0; pointer-events: none; }
.s1 .win-bar { display: flex; justify-content: space-between; background: var(--terra); color: var(--on-dark); border-bottom: 2px solid var(--ink); padding: 3px 10px; font-family: var(--font-display); font-size: 12px; letter-spacing: 1.2px; }
.s1 .win-bar i { font-style: normal; letter-spacing: 3px; }
.s1 .addr { background: var(--sand); border-bottom: 2px solid var(--ink); padding: 5px 12px; font-size: 13px; color: var(--ink-soft); }
.s1 .files { display: grid; grid-template-columns: repeat(6, 1fr); padding: 16px 20px; }
.s1 .file { display: flex; flex-direction: column; align-items: center; gap: 8px; padding: 10px 4px; font-size: 15px; border: 2px solid transparent; transition: all .2s steps(2); }
.s1.sel .file.b { background: var(--sage-hover); border: 2px dashed var(--ink); }
.s1 .status { border-top: 2px solid var(--ink); padding: 4px 12px; font-size: 12px; color: var(--ink-muted); }
/* ---- 放大後的 MP4 容器 ---- */
.s1 .box { position: absolute; left: 30px; top: 0; width: 600px; opacity: 0; transform: scale(.12); transform-origin: 299px 140px; }
.s1.zoom .box { opacity: 1; transform: none; transition-delay: .1s; }
.s1 .sec { font-size: 12px; color: var(--ink-muted); padding: 8px 12px 0; }
.s1 .tracks { padding: 8px 12px 4px; display: flex; flex-direction: column; gap: 8px; }
.s1 .trk { display: flex; align-items: center; gap: 10px; height: 28px; position: relative; }
.s1 .lab { width: 112px; flex: none; white-space: nowrap; font-size: 14px; }
.s1 .cells { flex: 1; display: flex; gap: 2px; height: 100%; }
.s1 .cells i { flex: 1 1 0; display: block; background: var(--c); }
.s1 .trk.v { --c: var(--video); }
.s1 .trk.t { --c: var(--terra); }
.s1 .trk.g { --c: var(--sage); }
.s1 .trk.h { --c: var(--terra-hover); }
.s1 .slot { position: relative; }
.s1 .real { transform-origin: left center; background: var(--cream); }
.s1.steal .real { transform: translate(646px, 30px) scale(.45); outline: 2px solid var(--ink); outline-offset: 4px; transition-delay: 1.3s; }
.s1 .fk { position: absolute; inset: 0; opacity: 0; transform-origin: left center; transform: translate(646px, 30px) scale(.45); }
.s1 .fk .lab { color: var(--terra-hover); }
.s1.fake .fk { opacity: 1; transform: none; outline: 2px dashed var(--terra-hover); outline-offset: 4px; }
.s1 .mdat { display: flex; gap: 2px; padding: 8px 12px 12px; }
.s1 .mdat i { flex: 1 1 0; height: 18px; display: block; border: 2px solid transparent; transition: all .3s steps(3); }
.s1 .mdat i.v { background: var(--video); }
.s1 .mdat i.a, .s1 .mdat i.c { background: var(--terra); }
.s1 .mdat i.b, .s1 .mdat i.d { background: var(--sage); }
.s1.steal .mdat i.b { background: transparent; border: 2px dashed var(--ink-dash); transition-delay: 1.3s; }
.s1.fake .mdat i.b { background: var(--terra-hover); border: 2px solid var(--ink); transition-delay: .3s; }
/* ---- 壞人 ---- */
.s1 .thief { position: absolute; left: 750px; top: 6px; width: 98px; height: 133px; opacity: 0; }
.s1 .thief svg { position: absolute; left: 0; top: 0; }
.s1 .thief .f1 { opacity: 0; }
.s1.steal .thief { opacity: 1; animation: thief-in 1.2s steps(10) both; }
.s1.steal .thief .f1 { animation: frame-a .3s steps(1) 4; }
.s1.steal .thief .f2 { animation: frame-b .3s steps(1) 4; }
@keyframes thief-in { from { transform: translateX(300px); } to { transform: translateX(0); } }
@keyframes frame-a { 0% { opacity: 1; } 50% { opacity: 0; } }
@keyframes frame-b { 0% { opacity: 0; } 50% { opacity: 1; } }
.s1 .leak { position: absolute; left: 650px; top: 200px; opacity: 0; }
.s1.steal .leak { opacity: 1; transition-delay: 1.6s; }
.s1 .warn { position: absolute; left: 650px; top: 262px; opacity: 0; transform: scale(.6); }
.s1 .bubble { position: absolute; left: 640px; top: -34px; background: var(--cream); border: 2px solid var(--ink); box-shadow: 3px 3px 0 0 var(--ink); padding: 3px 10px; font-size: 14px; white-space: nowrap; opacity: 0; transform: scale(.6); }
.s1.steal .bubble { opacity: 1; transform: none; transition-delay: 1.7s; }
.s1.fake .warn { opacity: 1; transform: none; transition-delay: .4s; }
.s1-foot { display: flex; gap: 14px; opacity: 0; }
.s1-foot.on { opacity: 1; }
</style>

<!--
傳統的多音軌影片，會把各國配音直接打包在封裝結構裡，只要用一般工具就能輕易抽離或竄改音軌，導致機密外洩，甚至散播錯誤訊息。
-->

---
clicks: 2
---

<Stage>
<div class="px-title"><span class="no">02</span><h1>本系統：把音軌藏進畫面像素</h1></div>
<div class="s2" :class="{ hide: $clicks >= 1, thief: $clicks >= 2 }">
  <div class="player card">
    <div class="card-head">B.mp4 · 播放中</div>
    <div class="screen">
      <PixelArt name="scene" :size="26" :refine="3" class="pic" />
      <PixelArt :rows="Array(72).fill('x'.repeat(130))" :size="4" :noise="0.07" class="bits" />
      <div class="scan"></div>
    </div>
    <div class="ctrl"><PixelArt name="play" :size="2" /><div class="bar"><i></i></div><span>00:12</span></div>
  </div>
  <div class="chips">
    <div class="chip t" style="--fx: -475px; --fy: 117px"><PixelArt name="note" :size="2" :colors="{ k: '#F5EFE2' }" />A1 · 中文</div>
    <div class="chip g" style="--fx: -475px; --fy: 65px"><PixelArt name="note" :size="2" />A2 · 日本語</div>
    <div class="chip t" style="--fx: -475px; --fy: 13px"><PixelArt name="note" :size="2" :colors="{ k: '#F5EFE2' }" />A3 · English</div>
    <div class="chip g" style="--fx: -475px; --fy: -39px"><PixelArt name="note" :size="2" />A4 · 한국어</div>
  </div>
  <div class="done tag sage lg"><PixelArt name="check" :size="3" />音軌已逐行藏進像素，畫面看起來完全一樣</div>
  <div class="villain">
    <div class="qq">？？？</div>
    <div class="body">
      <PixelArt name="thief1" :size="7" class="f1" />
      <PixelArt name="thief2" :size="7" class="f2" />
    </div>
  </div>
  <div class="probe card sand">
    <div class="card-head">抽取音軌</div>
    <div class="rows">
      <div v-for="t in ['A1 · 中文', 'A2 · 日本語', 'A3 · English', 'A4 · 한국어']" :key="t" class="row"><span>{{ t }}</span><span class="x"><PixelArt name="cross" :size="2" :colors="{ k: '#A34E32' }" />找不到</span></div>
    </div>
  </div>
  <div class="claim tag dark lg"><PixelArt name="check" :size="3" :colors="{ k: '#9BB58E' }" />隱藏音軌只有專用播放器讀得到</div>
</div>
</Stage>

<style>
.s2 { position: relative; height: 430px; }
/* ---- 播放器畫面 ---- */
.s2 .player { position: absolute; left: 40px; top: 0; width: 548px; }
.s2 .screen { position: relative; margin: 12px 12px 0; width: 520px; height: 286px; border: 2px solid var(--ink); overflow: hidden; }
.s2 .pic, .s2 .bits { position: absolute; left: 0; top: 0; display: block; }
.s2 .bits { opacity: 0; clip-path: inset(0 0 100% 0); }
.s2 .scan { position: absolute; left: 0; right: 0; top: 0; height: 6px; background: var(--sage); border-top: 2px solid var(--ink); border-bottom: 2px solid var(--ink); opacity: 0; }
.s2 .ctrl { display: flex; align-items: center; gap: 10px; padding: 10px 12px 12px; font-size: 13px; color: var(--ink-soft); }
.s2 .ctrl .bar { flex: 1; height: 10px; border: 2px solid var(--ink); background: var(--sand); }
.s2 .ctrl .bar i { display: block; width: 18%; height: 100%; background: var(--terra); }
/* ---- 音軌飛入 ---- */
.s2 .chips { position: absolute; left: 700px; top: 40px; display: flex; flex-direction: column; gap: 16px; }
.s2 .chip { width: 170px; height: 36px; display: flex; align-items: center; gap: 8px; padding: 0 12px; font-size: 15px; border: 2px solid var(--ink); box-shadow: 3px 3px 0 0 var(--ink); }
.s2 .chip.t { background: var(--terra); color: var(--on-dark); }
.s2 .chip.g { background: var(--sage); }
.s2.hide .chip { animation: fly .6s steps(6) both; }
.s2.hide .chip:nth-child(2) { animation-delay: .15s; }
.s2.hide .chip:nth-child(3) { animation-delay: .3s; }
.s2.hide .chip:nth-child(4) { animation-delay: .45s; }
@keyframes fly {
  from { transform: translate(0, 0) scale(1); opacity: 1; }
  80% { opacity: 1; }
  to { transform: translate(var(--fx), var(--fy)) scale(.15); opacity: 0; }
}
/* ---- 逐行掃描寫入 ---- */
.s2.hide .scan { animation: scan 1.8s steps(24) 1.1s both; }
@keyframes scan {
  0% { top: 0; opacity: 1; }
  99% { top: calc(100% - 10px); opacity: 1; }
  100% { top: calc(100% - 10px); opacity: 0; }
}
.s2.hide .bits { animation: reveal 1.8s steps(24) 1.1s both, vanish .5s steps(5) 3.1s forwards; }
@keyframes reveal {
  from { opacity: 1; clip-path: inset(0 0 100% 0); }
  to { opacity: 1; clip-path: inset(0 0 0 0); }
}
@keyframes vanish { from { opacity: 1; clip-path: inset(0); } to { opacity: 0; clip-path: inset(0); } }
.s2 .done { position: absolute; left: 40px; top: 382px; opacity: 0; }
.s2.hide .done { animation: px-pop .4s steps(4) 3.6s both; }
/* ---- 壞人：拿到影片卻一臉問號 ---- */
.s2 .villain { position: absolute; left: 700px; top: 0; display: flex; flex-direction: column; align-items: center; gap: 6px; opacity: 0; }
.s2 .villain .body { position: relative; width: 98px; height: 133px; }
.s2 .villain svg { position: absolute; left: 0; top: 0; }
.s2 .villain .f1 { opacity: 0; }
.s2 .qq { background: var(--cream); border: 2px solid var(--ink); box-shadow: 3px 3px 0 0 var(--ink); padding: 2px 12px; font-size: 22px; opacity: 0; }
.s2.thief .villain { opacity: 1; animation: walk-in 1.2s steps(10) both; }
.s2.thief .villain .f1 { animation: step-a .3s steps(1) 4; }
.s2.thief .villain .f2 { animation: step-b .3s steps(1) 4; }
.s2.thief .qq { animation: px-pop .3s steps(3) 2.2s both, px-bob .8s steps(2) 2.5s infinite; }
@keyframes walk-in { from { transform: translateX(300px); } to { transform: translateX(0); } }
@keyframes step-a { 0% { opacity: 1; } 50% { opacity: 0; } }
@keyframes step-b { 0% { opacity: 0; } 50% { opacity: 1; } }
.s2 .probe { position: absolute; left: 650px; top: 196px; width: 300px; opacity: 0; }
.s2.thief .probe { animation: px-rise .4s steps(4) 1.4s both; }
.s2 .rows { padding: 8px 12px 10px; display: flex; flex-direction: column; gap: 6px; }
.s2 .row { display: flex; justify-content: space-between; font-size: 14px; }
.s2 .row .x { display: inline-flex; align-items: center; gap: 6px; color: var(--terra); }
.s2 .claim { position: absolute; left: 40px; top: 382px; opacity: 0; }
.s2.thief .done { animation: none; opacity: 0; }
.s2.thief .claim { animation: px-pop .4s steps(4) 2.6s both; }
</style>

<!--
因此我們提出一套隱蔽保護方案：把所有多國音軌直接藏進影片的畫面像素中。若不用我們的專屬播放器，既找不到、也完全無法抽取裡面的隱藏音軌。
-->

---
clicks: 3
---

<Stage>
<div class="px-title"><span class="no">03</span><h1>藏得住還不夠：畫質不能被破壞</h1></div>
<div class="s3">
  <div class="cmps">
    <div class="cmp card sand">
      <div class="card-head">傳統 LSB 隱寫</div>
      <div class="cmp-body">
        <PixelArt name="scene" :size="15" :refine="3" :noise="$clicks >= 1 ? 0.24 : 0" class="pic" />
        <div class="res st-fast" :class="{ on: $clicks >= 1 }">
          <span class="tag terra"><PixelArt name="cross" :size="3" :colors="{ k: '#F5EFE2' }" />原始像素永久損毀</span>
        </div>
      </div>
    </div>
    <div class="cmp card double">
      <div class="card-head">RDH 可逆資料隱藏</div>
      <div class="cmp-body">
        <PixelArt name="scene" :size="15" :refine="3" class="pic" />
        <div class="res st-fast" :class="{ on: $clicks >= 2 }">
          <span class="swap">
            <span class="dir"><span class="end">原片</span><span class="arr embed"><b>嵌入</b><PixelArt name="arrowR" :size="3" :colors="{ k: '#A34E32' }" /></span><span class="end">藏密片</span></span>
            <span class="dir"><span class="end">原片</span><span class="arr back"><PixelArt name="arrowL" :size="3" :colors="{ k: '#8AA47D' }" /><b>還原</b></span><span class="end">藏密片</span></span>
          </span>
          <span class="tag sage"><PixelArt name="check" :size="3" />像素一字不差</span>
        </div>
      </div>
    </div>
  </div>
  <div class="s3-foot st-fast" :class="{ on: $clicks >= 3 }">
    <span class="tag dark lg">肉眼看不出差異 ＋ 解密後原片像素 100% 還原</span>
  </div>
  <div class="uses">
    <div class="use card in-rise d1"><PixelArt name="globe" :size="5" /><span>跨國影音發表</span></div>
    <div class="use card in-rise d2"><PixelArt name="shield" :size="5" /><span>司法 / 醫療取證</span></div>
  </div>
  <p class="note muted in-rise d3">高敏情境：原始像素本身就是證據</p>
</div>
</Stage>

<style>
.s3 { display: flex; flex-direction: column; align-items: center; }
.s3 .cmps { display: grid; grid-template-columns: 420px 420px; gap: 44px; }
.s3 .cmp-body { padding: 14px 16px; display: flex; flex-direction: column; align-items: center; gap: 12px; }
.s3 .pic { border: 2px solid var(--ink); display: block; }
.s3 .res { min-height: 34px; display: flex; align-items: center; gap: 14px; opacity: 0; transform: translateY(8px); }
.s3 .res.on { opacity: 1; transform: none; }
.s3 .swap { display: flex; flex-direction: column; gap: 4px; }
.s3 .dir { display: flex; align-items: center; gap: 6px; font-size: 13px; }
.s3 .dir .end { width: 44px; text-align: center; color: var(--ink-soft); }
.s3 .arr { display: inline-flex; align-items: center; gap: 4px; }
.s3 .arr b { font-size: 12px; font-weight: 700; }
.s3 .arr.embed b { color: var(--terra); }
.s3 .arr.back b { color: var(--sage-pressed); }
.small { font-size: 13px; }
.s3-foot { margin-top: 16px; height: 40px; display: flex; justify-content: center; align-items: center; opacity: 0; }
.s3-foot.on { opacity: 1; }
.s3 .uses { margin-top: 10px; width: 884px; display: flex; justify-content: space-between; }
.s3 .use { width: 300px; display: flex; align-items: center; justify-content: center; gap: 12px; padding: 8px 12px; font-size: 16px; }
.s3 .note { margin-top: 12px !important; font-size: 14px; text-align: center; }
</style>

<!--
但在跨國影音分發或高敏取證情境裡，藏得住還不夠，畫質更不能被破壞。傳統 LSB 隱寫會永久損毀原始像素；我們的系統採用可逆資料隱藏技術，不只肉眼看不出差異，解密後還能將原片像素一字不差地完全還原。
-->

---
clicks: 4
# 往後翻到第 05 頁時不使用翻頁效果，改由第 05 頁的放大動畫轉場
transition: none
---

<Stage>
<div class="px-title"><span class="no">04</span><h1>技術管線：亮度平面 × MP3 無損切片</h1></div>
<div class="s4" :class="{ y: $clicks >= 1, cut: $clicks >= 2, seg: $clicks >= 3, flow: $clicks >= 4 }">
  <div class="left">
    <div class="card frame">
      <div class="card-head"><span class="h-color">影片畫面 · YUV420p 彩色</span><span class="h-gray">Y 亮度平面 · 灰階</span></div>
      <div class="pad">
        <div class="pic">
          <PixelArt name="scene" :size="16" :refine="3" />
          <div class="gray">
            <PixelArt name="scene" :size="16" :refine="3" :colors="{ c: '#EFEFEF', h: '#727272', g: '#A9A9A9', G: '#989898', p: '#C9C9C9', s: '#E2E2E2' }" />
            <YPatch />
          </div>
        </div>
      </div>
    </div>
    <div class="ynote tag sage">只取 Y（亮度）通道承載資料</div>
  </div>
  <div class="right">
    <div class="feed">
      <div class="queue">
        <span class="tag mp3"><PixelArt name="note" :size="2" />ZH.mp3</span>
        <span class="tag mp3"><PixelArt name="note" :size="2" />EN.mp3</span>
        <span class="tag mp3"><PixelArt name="note" :size="2" />JA.mp3</span>
      </div>
      <PixelArt name="arrowR" :size="3" class="feed-ar" />
      <div class="slicer card">
        <div class="card-head">剪刀切片機</div>
        <div class="pad center"><PixelArt name="scissors" :size="3" class="sc" /></div>
      </div>
    </div>
    <div class="segs">
      <div class="seg m">Manifest<br><span>語系清單</span></div>
      <div class="seg c0">Chunk 0<br><span>前幾秒音訊</span></div>
      <div class="seg c1">Chunk 1<br><span>剩餘音訊</span></div>
    </div>
    <div class="eq">
      <span class="tag sage"><PixelArt name="check" :size="3" />在 MP3 Frame 邊界切割</span>
      <span class="tag dark">Chunk 0 + Chunk 1 == 原始 MP3（位元級一致）</span>
    </div>
    <div class="bits">
      <div class="rail"><i v-for="n in 63" :key="n" :style="{ '--i': n }" :class="n <= 13 ? 'm' : (n <= 30 ? 'c0' : 'c1')" /></div>
      <p class="small soft cap">依序寫入 Y 平面：Manifest → Chunk 0 → Chunk 1</p>
    </div>
  </div>
</div>
</Stage>

<style>
.s4 { display: grid; grid-template-columns: 360px 1fr; gap: 36px; }
.s4 .pad { padding: 10px; }
.s4 .center { display: flex; justify-content: center; }
/* ---- 彩色 → 灰階 ---- */
.s4 .card-head { position: relative; }
.s4 .h-gray { position: absolute; left: 10px; top: 4px; opacity: 0; }
.s4.y .h-color { opacity: 0; }
.s4.y .h-gray { opacity: 1; transition: opacity .2s steps(2) .9s; }
.s4 .pic { position: relative; width: 320px; height: 176px; border: 2px solid var(--ink); box-sizing: content-box; }
.s4 .pic svg { position: absolute; left: 0; top: 0; display: block; }
.s4 .pic .gray { position: absolute; inset: 0; clip-path: inset(0 0 100% 0); }
.s4.y .pic .gray { animation: to-gray 1s steps(11) both; }
@keyframes to-gray { from { clip-path: inset(0 0 100% 0); } to { clip-path: inset(0 0 0 0); } }
.s4 .ynote { margin-top: 16px; opacity: 0; }
.s4.y .ynote { animation: px-pop .4s steps(4) 1.1s both; }
/* ---- 多音軌進入切片 ---- */
.s4 .feed { display: flex; align-items: center; gap: 18px; height: 132px; }
.s4 .queue { display: flex; flex-direction: column; gap: 10px; width: 120px; }
.s4 .mp3 { background: var(--cream); opacity: 0; }
.s4.cut .mp3 { animation: feed 1.4s steps(12) both; }
.s4.cut .mp3:nth-child(2) { animation-delay: .2s; }
.s4.cut .mp3:nth-child(3) { animation-delay: .4s; }
@keyframes feed {
  0% { opacity: 0; transform: translateX(-30px); }
  30% { opacity: 1; transform: translateX(0); }
  70% { opacity: 1; transform: translateX(0); }
  100% { opacity: 0; transform: translateX(200px); }
}
.s4 .feed-ar, .s4 .slicer { opacity: 0; }
.s4.cut .feed-ar, .s4.cut .slicer { animation: px-pop .35s steps(4) both; }
.s4 .slicer { width: 190px; }
.s4.cut .sc { animation: snip .3s steps(2) 1.3s 4; }
@keyframes snip { 50% { transform: scaleX(.7); } }
/* ---- 切片結果 ---- */
.s4 .segs { display: flex; margin-top: 20px; border: 2px solid var(--ink); box-shadow: var(--shadow); width: fit-content; opacity: 0; transform: translateY(10px); transition: all .4s steps(4); }
.s4.seg .segs { opacity: 1; transform: none; }
.s4 .seg { padding: 8px 12px; font-size: 15px; line-height: 1.4; border-right: 2px solid var(--ink); box-sizing: border-box; }
.s4 .seg:last-child { border-right: 0; }
.s4 .seg span { font-size: 12px; }
.s4 .seg.m { background: var(--ink-active); color: var(--on-dark); width: 130px; }
.s4 .seg.c0 { background: var(--terra); color: var(--on-dark); width: 170px; }
.s4 .seg.c1 { background: var(--sage); width: 330px; }
.s4 .eq { margin-top: 14px; display: flex; gap: 12px; opacity: 0; transition: opacity .3s steps(3); }
.s4.seg .eq { opacity: 1; transition-delay: .3s; }
/* ---- 依序寫入（顏色與上方區段一一對應） ---- */
.s4 .bits { margin-top: 18px; opacity: 0; }
.s4.flow .bits { opacity: 1; }
.s4 .rail { display: flex; gap: 2px; width: fit-content; border: 2px solid var(--ink); background: var(--sand); padding: 3px; }
.s4 .rail i { width: 8px; height: 16px; display: block; opacity: 0; }
.s4 .rail i.m { background: var(--ink-active); }
.s4 .rail i.c0 { background: var(--terra); }
.s4 .rail i.c1 { background: var(--sage); }
.s4.flow .rail i { opacity: 1; transition: opacity .05s steps(1); transition-delay: calc(var(--i) * 30ms); }
.s4 .cap { margin-top: 8px !important; font-size: 13px; }
</style>

<!--
接下來說明技術如何實現。我們先從影片取出亮度通道，同時將多國 MP3 在 Frame 邊界進行位元組級無損切割，前置語系清單與前幾秒首塊音訊，讓後續播放能提早開播，且合併後與原音檔完全位元級一致。
-->

---
clicks: 4
---

<script setup>
// 像素值與示範數字集中在 components/ydata.ts（第 04 頁的灰階縮圖也用同一份資料）
import { AFTER, DEMO, gray, val } from './components/ydata'
</script>

<Stage>
<div class="px-title"><span class="no">05</span><h1>核心：Coltuc 低失真預測誤差擴張</h1></div>
<div class="s5" :class="{ pick: $clicks >= 1, pred: $clicks >= 2, emb: $clicks >= 3, dist: $clicks >= 4 }">
  <!-- 承接上一頁：同位置的 Y 亮度卡片，進場後放大到像素層級 -->
  <div class="ycard card">
    <div class="card-head">Y 亮度平面 · 灰階</div>
    <div class="pad"><div class="pic-slot"></div></div>
  </div>
  <div class="zoomer">
    <PixelArt name="scene" :size="16" :refine="3" :colors="{ c: '#EFEFEF', h: '#727272', g: '#A9A9A9', G: '#989898', p: '#C9C9C9', s: '#E2E2E2' }" />
    <YPatch />
  </div>
  <!-- 放大後：每格就是一顆像素的亮度值 -->
  <div class="grid">
    <i v-for="i in 64" :key="i" :style="{ background: gray(val(Math.floor((i - 1) / 8), (i - 1) % 8, $clicks >= 4)) }">{{ val(Math.floor((i - 1) / 8), (i - 1) % 8, $clicks >= 4) }}</i>
    <b v-for="k in 3" :key="'v' + k" class="vl" :style="{ left: (3 + 68 * k - 1.5) + 'px' }" />
    <b v-for="k in 3" :key="'h' + k" class="hl" :style="{ top: (3 + 68 * k - 1.5) + 'px' }" />
    <b class="hit" />
  </div>
  <p class="grid-cap muted">放大後每一格 = 一顆像素的亮度值（0–255）</p>
  <!-- 取出的四顆像素 -->
  <div class="big">
    <div class="cell nw"><b>nw</b><span class="v">{{ $clicks >= 4 ? AFTER.nw : DEMO.nw }}</span><span class="du st-fast">+1</span></div>
    <div class="cell n"><b>n</b><span class="v">{{ $clicks >= 4 ? AFTER.n : DEMO.n }}</span><span class="du st-fast">−1</span></div>
    <div class="cell w"><b>w</b><span class="v">{{ DEMO.w }}</span><span class="du st-fast zero">±0</span></div>
    <div class="cell x"><b>x</b><span class="v">{{ DEMO.x }}</span><span class="du st-fast zero">±0</span></div>
  </div>
  <!-- 用這四顆像素實際算一次 -->
  <div class="calc">
    <div class="step st-fast s-pred">
      <span class="lbl">① 用鄰居猜 x</span>
      <div class="eqn"><span class="chip n">158</span>+<span class="chip w">155</span>−<span class="chip nw">152</span>=<span class="chip res">161</span></div>
      <span class="hint">預測值 x̂ = n + w − nw</span>
    </div>
    <div class="step st-fast s-pred2">
      <span class="lbl">② 算誤差多少</span>
      <div class="eqn"><span class="chip x">162</span>−<span class="chip res">161</span>=<span class="chip err">p = 1</span></div>
    </div>
    <div class="step st-fast s-emb">
      <span class="lbl">③ 藏入位元</span>
      <div class="eqn"><span class="note">p 在 −1~1 之間 → 可藏</span><span class="chip bit">b = 1</span></div>
      <div class="eqn"><span class="chip err">P = 2×1 + 1 = 3</span><span class="note">需要的變化量</span><span class="chip d">d = 3 − 1 = 2</span></div>
    </div>
    <div class="step st-fast s-dist">
      <span class="lbl">④ 把 d 分給四顆像素</span>
      <div class="eqn"><span class="chip nw">nw +1</span><span class="chip n">n −1</span><span class="chip w">w ±0</span><span class="chip x">x ±0</span></div>
      <div class="eqn ok"><PixelArt name="check" :size="2" :colors="{ k: '#8AA47D' }" /><span>新誤差 162 − (157 + 155 − 153) = 3 = P → 解碼可完整還原</span></div>
    </div>
  </div>
</div>
<div class="s5-foot st-fast" :class="{ on: $clicks >= 4 }">
  <span class="tag sage lg">變動分散到四顆像素 → 均方失真大幅降低</span>
  <span class="tag dark lg">每顆像素灰階變動 |Δ| ≤ 1</span>
</div>
</Stage>

<style>
.s5 { position: relative; height: 436px; overflow: hidden; }
/* ---- 承接上一頁的 Y 卡片（位置、尺寸與第 04 頁相同） ---- */
.s5 .ycard { position: absolute; left: 0; top: 0; width: 360px; }
.s5 .pad { padding: 10px; }
.s5 .pic-slot { width: 320px; height: 176px; border: 2px solid var(--ink); box-sizing: content-box; }
.s5 .zoomer { position: absolute; left: 14px; top: 43.5px; width: 320px; height: 176px; transform-origin: 72px 104px; }
.s5 .zoomer svg { display: block; }
.live .s5 .ycard { animation: chrome-out .3s steps(3) both; }
.live .s5 .zoomer { animation: zoom-in 1.2s steps(12, jump-start) both; }
@keyframes chrome-out { to { opacity: 0; } }
@keyframes zoom-in {
  0% { transform: none; opacity: 1; }
  70% { opacity: 1; }
  /* 原圖每顆像素 2px × 17 = 34px，且像素局部左上角移到數值格第一格 (3, 23) → 逐格對齊 */
  100% { transform: translate(-83px, -124.5px) scale(17); opacity: 0; }
}
/* ---- 像素格 ---- */
.s5 .grid { position: absolute; left: 0; top: 20px; display: grid; grid-template-columns: repeat(8, 34px); grid-auto-rows: 34px; background: var(--ink); padding: 3px; box-shadow: var(--shadow); opacity: 0; }
.live .s5 .grid { animation: grid-in .4s steps(4) .85s both; }
@keyframes grid-in { from { opacity: 0; } to { opacity: 1; } }
.s5 .grid .vl, .s5 .grid .hl { position: absolute; background: var(--ink); }
.s5 .grid .vl { top: 3px; bottom: 3px; width: 3px; }
.s5 .grid .hl { left: 3px; right: 3px; height: 3px; }
.s5 .grid .hit { position: absolute; left: 139px; top: 71px; width: 68px; height: 68px; border: 4px solid var(--terra); box-sizing: border-box; opacity: 0; transition: opacity .2s steps(2); }
.s5.pick .grid .hit { opacity: 1; }
.s5 .grid i { display: flex; align-items: center; justify-content: center; font-style: normal; font-size: 11px; color: var(--ink); }
.s5 .grid-cap { position: absolute; left: 0; top: 308px; font-size: 13px; opacity: 0; }
.live .s5 .grid-cap { animation: grid-in .3s steps(3) 1.1s both; }
/* ---- 取出的四顆像素 ---- */
.s5 .big { position: absolute; left: 330px; top: 20px; display: grid; grid-template-columns: 92px 92px; grid-template-rows: 92px 92px; border: 4px solid var(--terra); box-shadow: var(--shadow); opacity: 0; }
.s5.pick .big { opacity: 1; }
.s5 .cell { position: relative; border: 1px solid var(--ink); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px; transform-origin: 0 0; }
.s5 .cell.nw { background: rgb(152,152,152); } .s5 .cell.n { background: rgb(158,158,158); }
.s5 .cell.w { background: rgb(155,155,155); } .s5 .cell.x { background: rgb(162,162,162); }
.s5 .cell b { font-family: var(--font-display); font-size: 14px; color: var(--ink-soft); }
.s5 .cell .v { font-size: 26px; line-height: 1; }
.s5.pick .cell { animation: pop-out .6s steps(6) both; }
.s5.pick .cell.nw { --fx: -195px; --fy: 67px; }
.s5.pick .cell.n { --fx: -253px; --fy: 67px; }
.s5.pick .cell.w { --fx: -195px; --fy: 9px; }
.s5.pick .cell.x { --fx: -253px; --fy: 9px; }
@keyframes pop-out { from { transform: translate(var(--fx), var(--fy)) scale(.37); } to { transform: none; } }
.s5 .du { position: absolute; right: 4px; top: 4px; font-size: 13px; padding: 0 4px; border: 2px solid var(--ink); background: var(--terra); color: var(--on-dark); opacity: 0; }
.s5 .du.zero { background: var(--sand); color: var(--ink-muted); }
.s5.dist .du { opacity: 1; transform: none; }
/* ---- 實算步驟 ---- */
.s5 .calc { position: absolute; left: 556px; top: 12px; width: 452px; display: flex; flex-direction: column; gap: 8px; }
.s5 .step { display: flex; flex-direction: column; gap: 4px; padding: 5px 10px 6px; border: 2px solid var(--ink); background: var(--cream); box-shadow: 3px 3px 0 0 var(--ink); opacity: 0; transform: translateY(8px); }
.s5.pred .s-pred, .s5.pred .s-pred2, .s5.emb .s-emb, .s5.dist .s-dist { opacity: 1; transform: none; }
.s5.pred .s-pred2 { transition-delay: .35s; }
.s5 .lbl { font-size: 13px; color: var(--terra); }
.s5 .eqn { display: flex; align-items: center; flex-wrap: wrap; gap: 6px; font-size: 16px; }
.s5 .hint, .s5 .note { font-size: 12px; color: var(--ink-muted); }
.s5 .chip { font-size: 14px; padding: 0 7px; border: 2px solid var(--ink); background: var(--sand); }
.s5 .chip.nw { background: rgb(152,152,152); } .s5 .chip.n { background: rgb(158,158,158); }
.s5 .chip.w { background: rgb(155,155,155); } .s5 .chip.x { background: rgb(162,162,162); }
.s5 .chip.res { background: var(--cream); }
.s5 .chip.err { background: var(--terra-buffer); }
.s5 .chip.bit { background: var(--terra); color: var(--on-dark); }
.s5 .chip.d { background: var(--sage); }
.s5 .eqn.ok { font-size: 13px; color: var(--sage-pressed); gap: 6px; }
.s5-foot { position: absolute; left: 0; right: 0; bottom: 0; display: flex; gap: 16px; justify-content: center; opacity: 0; }
.s5-foot.on { opacity: 1; transition-delay: .3s; }
</style>

<!--
核心演算法採用 Coltuc 低失真預測誤差擴張。我們把亮度面切成互不相交的 2×2 區塊，透過 JPEG4 預測器算出誤差 p；嵌入資料或平移避讓後，把變化量四等分散到區塊內四個像素。這讓均方失真大幅降低，並嚴格保證每個像素的灰階變動絕不超過正負一。
-->

---
clicks: 4
---

<Stage>
<div class="px-title"><span class="no">06</span><h1>防溢位：安全區間 × skip-map</h1></div>
<div class="s6" :class="{ safe: $clicks >= 1, skip: $clicks >= 2, top: $clicks >= 3, pack: $clicks >= 4 }">
  <div class="axis">
    <div class="ruler">
      <div class="fill"></div>
      <div class="end l"></div>
      <div class="end r"></div>
      <div class="safebox st-fast"><span class="tag cream">安全區間 [2, 253]</span></div>
    </div>
    <div class="ticks"><span class="terra-t" style="left:0">0–1 溢位風險</span><span class="mid">亮度 Y（0 ~ 255）· 不使用截斷 clipping，保證可逆</span><span class="r terra-t" style="left:964px">254–255 溢位風險</span></div>
  </div>
  <div class="row">
    <div class="frame-d card">
      <div class="card-head">Y 平面配置</div>
      <div class="pad">
        <div class="reserved st-fast">頂部 2 列保留像素 · LSB</div>
        <div class="blocks">
          <i v-for="n in 72" :key="n" :class="{ sk: [4, 15, 16, 29, 41, 58, 67].includes(n) }"><span v-if="[4, 15, 16, 29, 41, 58, 67].includes(n)">S</span></i>
        </div>
      </div>
    </div>
    <div class="flow">
      <div class="step card st-fast s-a">
        <div class="card-head">① 邊界區塊 → skip-map</div>
        <div class="pad bitsrow"><b v-for="(v, i) in '000100000000001100000000000010000000'.split('')" :key="i" :class="{ one: v === '1' }">{{ v }}</b></div>
        <div class="pad tight"><span class="tag terra">Skip：灰階超出安全區間的區塊</span></div>
      </div>
      <div class="step card st-fast s-b">
        <div class="card-head">② 壓縮 skip-map → 頂部保留列 LSB</div>
        <div class="pad small soft">解碼時先讀這裡，解決「要先看地圖」的雞生蛋問題</div>
      </div>
      <div class="step card st-fast s-c">
        <div class="card-head">③ 舊 LSB 備份 → 跟音軌一起藏</div>
        <div class="pad parcel-row"><span class="tag cream">saved_lsb</span><span class="muted">＋ 音軌 payload → 下方 2×2 區塊（Coltuc）</span></div>
      </div>
    </div>
  </div>
</div>
</Stage>

<style>
.s6 .axis { position: relative; margin-bottom: 34px; }
.s6 .ruler { position: relative; height: 24px; background: var(--sand); border: 2px solid var(--ink); width: 964px; }
.s6 .end { position: absolute; top: 0; bottom: 0; width: 8px; background: var(--terra); z-index: 1; }
/* 2–253 安全區間：整段填滿綠色，只留頭尾 0–1 / 254–255 為紅色 */
.s6 .fill { position: absolute; top: 0; bottom: 0; left: 8px; right: 8px; background: var(--sage); transform: scaleX(0); transition: transform .4s steps(8); }
.s6.safe .fill { transform: none; }
.s6 .end.l { left: 0; } .s6 .end.r { right: 0; }
.s6 .safebox { position: absolute; left: 8px; right: 8px; z-index: 2; top: -8px; bottom: -8px; border: 3px solid var(--ink); display: flex; align-items: center; justify-content: center; opacity: 0; transform: scaleX(.2); }
.s6.safe .safebox { opacity: 1; transform: none; }
.s6 .ticks { position: relative; height: 18px; margin-top: 10px; font-size: 12px; color: var(--ink-muted); }
.s6 .ticks span { position: absolute; top: 0; white-space: nowrap; }
.s6 .ticks span.r { transform: translateX(-100%); }
.s6 .ticks span.mid { left: 482px; transform: translateX(-50%); }
.s6 .row { display: grid; grid-template-columns: 420px 1fr; gap: 30px; }
.s6 .pad { padding: 10px 12px; }
.s6 .pad.tight { padding-top: 0; }
.s6 .reserved { border: 2px solid var(--ink); background: var(--sand); font-size: 12px; text-align: center; padding: 3px; margin-bottom: 6px; }
.s6.top .reserved { background: var(--sage); animation: px-flash .5s steps(2) 3; outline: 2px solid var(--sage); }
.s6 .blocks { display: grid; grid-template-columns: repeat(12, 1fr); gap: 3px; }
.s6 .blocks i { height: 26px; background: var(--sand-pressed); border: 1px solid var(--ink-muted); display: flex; align-items: center; justify-content: center; font-size: 12px; font-style: normal; transition: background .3s steps(3); }
.s6 .blocks i span { opacity: 0; color: var(--on-dark); }
.s6.skip .blocks i.sk { background: var(--terra); border-color: var(--ink); }
.s6.skip .blocks i.sk span { opacity: 1; }
.s6.pack .blocks i:not(.sk) { background: var(--sage-hover); }
.s6 .flow { display: flex; flex-direction: column; gap: 14px; }
.s6 .step { opacity: 0; transform: translateX(16px); }
.s6.skip .s-a, .s6.top .s-b, .s6.pack .s-c { opacity: 1; transform: none; }
.s6 .bitsrow { display: flex; gap: 1px; flex-wrap: nowrap; }
.s6 .bitsrow b { width: 13px; flex: none; text-align: center; font-size: 13px; color: var(--ink-muted); }
.s6 .bitsrow b.one { color: var(--on-dark); background: var(--terra); }
.s6 .parcel-row { display: flex; align-items: center; gap: 10px; font-size: 14px; }
</style>

<!--
為了防止溢位又不使用會破壞可逆性的截斷，我們只在 2 到 253 的安全區間處理，並為跳過的邊界區塊建立 skip-map。為了解決解碼時要先看地圖的雞生蛋問題，我們將壓縮後的地圖放進頂部保留列的 LSB，同時把原本被蓋掉的舊 LSB 備份起來，跟著音軌一起透過 Coltuc 藏進下方像素。
-->

---
clicks: 4
---

<script setup>
// skip-map 標記的邊界區塊位置（畫面座標，px）
const MARKS = [[316, 30], [344, 60], [28, 206], [162, 218], [404, 138], [88, 102]]
</script>

<Stage>
<div class="px-title"><span class="no">07</span><h1>逆向還原：所有像素都 100% 復原</h1></div>
<div class="s7" :class="{ c1: $clicks >= 1, c2: $clicks >= 2, c3: $clicks >= 3, done: $clicks >= 4 }">
  <div class="steps">
    <div class="st-card card" v-click="1"><span class="tag terra">1</span><b>讀取頂部 LSB</b><span class="small muted">取出壓縮 skip-map</span></div>
    <span class="ar" v-click="2"><PixelArt name="arrow" :size="4" /></span>
    <div class="st-card card" v-click="2"><span class="tag terra">2</span><b>展開 skip-map</b><span class="small muted">確定哪些區塊被跳過</span></div>
    <span class="ar" v-click="3"><PixelArt name="arrow" :size="4" /></span>
    <div class="st-card card" v-click="3"><span class="tag terra">3</span><b>擴張值逆變換</b><span class="small muted">取出音訊及LSB原像素</span></div>
    <span class="ar" v-click="4"><PixelArt name="arrow" :size="4" /></span>
    <div class="st-card card" v-click="4"><span class="tag terra">4</span><b>填回頂部像素</b><span class="small muted">頂部 LSB像素復原</span></div>
  </div>
  <!-- 還原畫面跟著四步驟同步變化 -->
  <div class="view">
    <div class="viewer">
      <div class="frame card">
        <div class="screen">
          <PixelArt name="scene" :size="22" :refine="3" class="pic" />
          <PixelArt :rows="Array(121).fill('x'.repeat(220))" :size="2" :noise="0.012" class="bits" />
          <div class="band"></div>
          <i v-for="(m, i) in MARKS" :key="i" class="mk" :style="{ left: m[0] + 'px', top: m[1] + 'px', animationDelay: i * 0.08 + 's' }" />
        </div>
        <span class="band-lbl tag terra">頂部 2 列 LSB</span>
      </div>
      <div class="prog">
        <span class="small">還原進度</span>
        <div class="bar"><i v-for="k in 4" :key="k" :class="{ on: $clicks >= k }" /></div>
        <b>{{ [0, 25, 50, 75, 100][Math.min($clicks, 4)] }}%</b>
      </div>
    </div>
    <div class="out">
      <p class="small muted out-cap">③ 取出的資料</p>
      <div class="chip t" style="--fx: -363px; --fy: 79px"><PixelArt name="note" :size="2" :colors="{ k: '#F5EFE2' }" />A1 · 中文</div>
      <div class="chip g" style="--fx: -363px; --fy: 33px"><PixelArt name="note" :size="2" />A2 · 日本語</div>
      <div class="chip t" style="--fx: -363px; --fy: -13px"><PixelArt name="note" :size="2" :colors="{ k: '#F5EFE2' }" />A3 · English</div>
      <div class="chip g" style="--fx: -363px; --fy: -59px"><PixelArt name="note" :size="2" />A4 · 한국어</div>
      <div class="chip c lsb">saved_lsb</div>
      <span class="ok-tag tag sage lg"><PixelArt name="check" :size="3" />100% 位元級復原</span>
    </div>
  </div>
</div>
</Stage>

<style>
.s7 .steps { display: flex; align-items: center; gap: 12px; }
.s7 .st-card { flex: 1; padding: 12px; display: flex; flex-direction: column; gap: 8px; align-items: flex-start; min-height: 120px; }
.s7 .st-card b { font-size: 17px; }
.s7 .ar { flex: none; display: flex; }
/* 箭頭先從左側滑出，下一張步驟卡再接著出現 */
.s7 .ar.slidev-vclick-hidden { transform: translateX(-12px); }
.s7 .steps .st-card.slidev-vclick-target ~ .st-card.slidev-vclick-target { transition-delay: .25s !important; }
.s7 .view { display: flex; justify-content: center; align-items: flex-start; gap: 48px; margin-top: 22px; }
.s7 .viewer { display: flex; flex-direction: column; gap: 12px; }
.s7 .frame { position: relative; padding: 8px; outline: 3px solid transparent; outline-offset: 4px; }
.s7 .screen { position: relative; width: 440px; height: 242px; overflow: hidden; }
.s7 .pic, .s7 .bits { position: absolute; left: 0; top: 0; display: block; }
/* 藏密畫面：帶 LSB 雜訊；第 4 步由上往下掃掉 */
.s7 .bits { opacity: .45; clip-path: inset(0 0 0 0); transition: clip-path .8s steps(8); }
.s7.done .bits { clip-path: inset(100% 0 0 0); }
/* ① 頂部保留列閃爍 */
.s7 .band { position: absolute; left: 0; right: 0; top: 0; height: 12px; background: var(--terra); opacity: 0; }
.s7.c1 .band { animation: band-blink .3s steps(1) 6 both; opacity: .9; }
.s7.done .band { animation: none; background: var(--sage); opacity: 0; transition: opacity .3s steps(3) .9s; }
@keyframes band-blink { 0% { opacity: .95; } 50% { opacity: .15; } }
.s7 .band-lbl { position: absolute; right: calc(100% + 14px); top: 4px; white-space: nowrap; opacity: 0; transition: opacity .2s steps(2); }
.s7.c1 .band-lbl { opacity: 1; }
.s7.done .band-lbl { opacity: 0; }
/* ② skip-map 紅點 */
.s7 .mk { position: absolute; width: 14px; height: 14px; background: var(--terra); border: 2px solid var(--cream); outline: 2px solid var(--ink); opacity: 0; }
.s7.c2 .mk { animation: px-pop .3s steps(3) both; }
.s7.done .mk { animation: mk-out .3s steps(3) .5s both; }
@keyframes mk-out { from { opacity: 1; } to { opacity: 0; } }
/* 還原進度 */
.s7 .prog { display: flex; align-items: center; gap: 10px; }
.s7 .prog .bar { flex: 1; display: grid; grid-template-columns: repeat(4, 1fr); gap: 3px; height: 16px; padding: 2px; border: 2px solid var(--ink); background: var(--sand); }
.s7 .prog .bar i { background: transparent; transition: background .2s steps(2); }
.s7 .prog .bar i.on { background: var(--terra); }
.s7.done .prog .bar i.on { background: var(--sage-pressed); }
.s7 .prog b { width: 48px; text-align: right; font-size: 18px; }
/* ③ 取出的音訊與舊 LSB */
.s7 .out { position: relative; width: 260px; display: flex; flex-direction: column; gap: 10px; }
.s7 .out-cap { margin: 0; opacity: 0; }
.s7.c3 .out-cap { opacity: 1; }
.s7 .chip { width: 170px; height: 36px; display: flex; align-items: center; gap: 8px; padding: 0 12px; font-size: 15px; border: 2px solid var(--ink); box-shadow: 3px 3px 0 0 var(--ink); opacity: 0; }
.s7 .chip.t { background: var(--terra); color: var(--on-dark); }
.s7 .chip.g { background: var(--sage); }
.s7 .chip.c { background: var(--cream); }
.s7.c3 .chip { animation: pop-from .5s steps(5) both; }
.s7.c3 .chip:nth-of-type(2) { animation-delay: .1s; }
.s7.c3 .chip:nth-of-type(3) { animation-delay: .2s; }
.s7.c3 .chip:nth-of-type(4) { animation-delay: .3s; }
.s7.c3 .chip.lsb { --fx: -363px; --fy: -105px; --bx: -363px; --by: -220px; animation-delay: .45s; }
@keyframes pop-from { from { opacity: 1; transform: translate(var(--fx), var(--fy)) scale(.3); } to { opacity: 1; transform: none; } }
/* ④ saved_lsb 飛回頂部保留列 */
.s7.done .chip.lsb { animation: lsb-back .6s steps(6) both; }
@keyframes lsb-back { from { opacity: 1; transform: none; } 90% { opacity: 1; } to { opacity: 0; transform: translate(var(--bx, -360px), var(--by, -214px)) scale(.4); } }
.s7 .ok-tag { position: absolute; left: 0; bottom: 0; white-space: nowrap; opacity: 0; transition: opacity .2s steps(2); }
.s7.done .ok-tag { opacity: 1; transition-delay: .9s; }
.s7.done .frame { animation: px-flash .5s steps(2) .9s 3; outline-color: var(--sage); }
</style>

<!--
解碼時，只要先讀頂部 LSB 取得地圖，就能確定性地逆向還原下方像素，再把備份的舊 LSB 還回頂部，連保留列都做到 100% 位元級復原。
-->

---
clicks: 3
---

<!--
數據來源（皆為 repo 內原始 log）：
  src/test/video/pixel_jimmy/verify_log.txt      → 179/179 嵌入幀位元級相同、max|Δ| = 1
  src/test/video/xiph/load_sweep/summary.md      → Coltuc 24/24 案例可逆（4 支 × 6 種負載）
  src/test/video/pixel_jimmy/e2e_log.txt         → 14 條語音軌 SHA-256 相同
  src/test/video/images/distortion_model_log.txt → 8,670,602 區塊、模型 PSNR 誤差 ≤ 0.01 dB
-->

<Stage>
<div class="px-title"><span class="no">08</span><h1>驗證結果</h1></div>
<div class="s8" :class="{ a: $clicks >= 1, b: $clicks >= 2, c: $clicks >= 3 }">
  <div class="vc card v1">
    <PixelArt name="check" :size="5" :colors="{ k: '#8AA47D' }" />
    <span class="lbl">畫面還原</span>
    <div class="big"><CountUp :to="179" :run="$clicks >= 1" :steps="12" /><small> / 179</small></div>
    <p>嵌入幀與原片逐位元相同</p>
    <span class="tag sand-t">所有測試影片皆100%還原</span>
  </div>
  <div class="vc card v2">
    <PixelArt name="check" :size="5" :colors="{ k: '#8AA47D' }" />
    <span class="lbl">音軌還原</span>
    <div class="big"><CountUp :to="14" :run="$clicks >= 2" :steps="10" /><small> / 14</small></div>
    <p>多音軌 SHA-256 與原檔相同</p>
    <span class="tag sand-t">位元組完全一致</span>
  </div>
  <div class="vc card v3">
    <PixelArt name="check" :size="5" :colors="{ k: '#8AA47D' }" />
    <span class="lbl">失真模型</span>
    <div class="big">≤ 0.01<small> dB</small></div>
    <p>理論預測與實測 PSNR 的差距</p>
    <span class="tag sand-t">867 萬個區塊驗證，全部符合</span>
  </div>
</div>
</Stage>

<style>
.s8 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 32px; margin-top: 70px; }
.s8 .vc { display: flex; flex-direction: column; align-items: center; gap: 10px; padding: 30px 18px 26px; text-align: center; box-shadow: var(--shadow-lg); opacity: 0; transform: translateY(14px); transition: opacity .3s steps(3), transform .3s steps(3); }
.s8.a .v1, .s8.b .v2, .s8.c .v3 { opacity: 1; transform: none; }
.s8 .lbl { font-size: 18px; color: var(--ink-soft); }
.s8 .big { font-size: 56px; line-height: 1.1; color: var(--terra); }
.s8 .big small { font-size: 24px; color: var(--ink-muted); }
.s8 p { margin: 0; font-size: 17px; }
.s8 .sand-t { margin-top: 8px; background: var(--sand); font-size: 14px; padding: 3px 10px; }
</style>

<!--
接著看實際驗證。第一，1080p 實拍影片的 179 個嵌入幀全數與原片逐位元相同，國際標準 Xiph 影片的 24 個測試案例也全部可逆。第二，藏進去的 14 條語音軌解出後，SHA-256 與原檔完全相同。第三，我們用 867 萬個 2×2 區塊檢驗失真模型，沒有任何一個不符，理論預測的 PSNR 與實測差距在 0.01 分貝以內。
-->

---
clicks: 2
---

<!--
數據來源（皆為 repo 內原始 log，PSNR 一律 MSE-first）：
  src/test/video/pixel_jimmy/verify_log.txt  → 嵌入幀 54.9640 dB、全片 61.0088 dB（720 幀，179 嵌入幀）
  src/test/video/pixel_jimmy/e2e_log.txt     → 14 軌總長 10,077,275 bytes
  src/test/video/xiph/load_sweep/summary.md  → load=100% 嵌入幀：Coltuc 51.62～55.51 dB、Checkerboard 43.06～48.27 dB
    差距：crowd_run +8.50、park_joy +8.56、old_town_cross +8.54、sintel +7.24 dB
-->

<Stage>
<div class="px-title"><span class="no">09</span><h1>畫質評估：PSNR 實測結果</h1></div>
<div class="s9" :class="{ real: $clicks >= 1, xiph: $clicks >= 2 }">
  <div class="chart">
    <div class="grp muted small">1080p 實拍片段藏入 14 條語音軌</div>
    <div class="r">
      <span class="lbl">嵌入幀</span>
      <div class="track"><div class="bar sage-b st" :style="{ width: ($clicks >= 1 ? 384.7 : 0) + 'px' }"></div><span class="val st-fast" :class="{ on: $clicks >= 1 }">54.96 dB</span></div>
    </div>
    <div class="r">
      <span class="lbl">全片</span>
      <div class="track"><div class="bar sage-b st" :style="{ width: ($clicks >= 1 ? 427.1 : 0) + 'px' }"></div><span class="val st-fast" :class="{ on: $clicks >= 1 }">61.01 dB</span></div>
    </div>
    <div class="grp muted small">Xiph 測試影片 · 各方法皆滿載時的嵌入幀</div>
    <div class="r">
      <span class="lbl">本系統方法</span>
      <div class="track"><div class="bar sage-b st" :style="{ width: ($clicks >= 2 ? 361.3 : 0) + 'px' }"></div><div class="bar range g st" :style="{ width: ($clicks >= 2 ? 27.3 : 0) + 'px' }"></div><span class="val st-fast" :class="{ on: $clicks >= 2 }">51.6～55.5 dB</span></div>
    </div>
    <div class="r">
      <span class="lbl">傳統棋盤式 PEE</span>
      <div class="track"><div class="bar buf-b st" :style="{ width: ($clicks >= 2 ? 301.4 : 0) + 'px' }"></div><div class="bar range b st" :style="{ width: ($clicks >= 2 ? 36.5 : 0) + 'px' }"></div><span class="val st-fast" :class="{ on: $clicks >= 2 }">43.1～48.3 dB</span></div>
    </div>
    <div class="ref st-fast" :class="{ on: $clicks >= 1 }"></div>
    <div class="axis-x"><span v-for="t in [0, 10, 20, 30, 40, 50, 60, 70]" :key="t" :style="{ left: (t * 7) + 'px' }">{{ t }}</span></div>
    <p class="axis-cap muted small">PSNR（dB）· 先平均 MSE 再換算</p>
  </div>
  <div class="side">
    <div class="note card sand st-fast" :class="{ on: $clicks >= 1 }"><div class="pad"><span class="small muted">PSNR 參考標準</span><b class="display">&gt; 40 dB</b><span class="small muted">人眼幾乎看不出差異</span></div></div>
    <div class="note card st-fast" :class="{ on: $clicks >= 2 }"><div class="pad"><span class="small muted">滿載時嵌入幀畫質</span><b class="display terra-t">+7.2～8.6 dB</b><span class="small muted">高於傳統棋盤式 PEE</span></div></div>
    <span class="tag sage lg badge st-fast" :class="{ on: $clicks >= 2 }">每像素 max|Δ| = 1</span>
  </div>
</div>
</Stage>

<style>
.s9 { display: grid; grid-template-columns: 1fr 210px; gap: 26px; margin-top: 10px; }
.s9 .chart { position: relative; }
.s9 .grp { margin: 10px 0 4px 170px !important; }
.s9 .r { display: flex; align-items: center; height: 48px; }
.s9 .lbl { width: 170px; flex: none; font-size: 15px; text-align: right; padding-right: 14px; }
.s9 .track { position: relative; display: flex; align-items: center; height: 30px; flex: 1; }
.s9 .bar { height: 28px; border: 2px solid var(--ink); flex: none; }
.s9 .bar.st { transition: width .6s steps(10); }
.s9 .bar.range { border-left: 0; }
.s9 .sage-b { background: var(--sage); }
.s9 .buf-b { background: var(--terra-buffer); }
.s9 .range.g { background: var(--sage-hover); border-style: dashed; }
.s9 .range.b { background: var(--sand); border-style: dashed; }
.s9 .val { margin-left: 10px; font-size: 15px; white-space: nowrap; }
.s9 .val.st-fast { opacity: 0; } .s9 .val.on { opacity: 1; transition-delay: .5s; }
.s9 .axis-x { position: relative; margin-left: 170px; height: 20px; border-top: 2px solid var(--ink); margin-top: 8px; font-size: 12px; color: var(--ink-muted); }
.s9 .axis-x span { position: absolute; top: 4px; transform: translateX(-50%); }
/* 40 dB 參考線：超過即人眼幾乎看不出差異 */
.s9 .ref { position: absolute; left: calc(170px + 280px); top: 40px; bottom: 52px; border-left: 2px dashed var(--terra); opacity: 0; }
.s9 .ref.on { opacity: 1; }
.s9 .axis-cap { margin: 4px 0 0 170px !important; }
.s9 .side { display: flex; flex-direction: column; gap: 16px; padding-top: 30px; }
.s9 .note .pad { padding: 12px; display: flex; flex-direction: column; gap: 4px; }
.s9 .note b { font-family: var(--font-body); font-size: 26px; }
.s9 .note, .s9 .badge { opacity: 0; transform: translateY(10px); }
.s9 .note.on, .s9 .badge.on { opacity: 1; transform: none; }
.s9 .badge { align-self: flex-start; }
</style>

<!--
畫質部分，PSNR 一律先平均 MSE 再換算；一般而言 PSNR 超過 40 分貝，人眼就幾乎看不出差異。在 1080p 實拍影片中藏入 14 條語音軌、約 10 MB 時，嵌入幀 PSNR 為 54.96 分貝，全片達 61 分貝。在國際標準 Xiph 影片的滿載測試中，本系統的嵌入幀畫質落在 51.6 到 55.5 分貝，比傳統棋盤式 PEE 高出 7.2 到 8.6 分貝，而且每顆像素的最大變動嚴格控制在 1 以內。
-->

---
clicks: 3
---

<Stage>
<div class="px-title"><span class="no">10</span><h1>串流即播：不必等整部掃完</h1></div>
<div class="s10">
  <div class="prog-wrap">
    <div class="ms ms1 st-fast" :class="{ on: $clicks >= 1 }"><span class="tag dark">Frame 1 → 231 B 語系清單</span><i></i></div>
    <div class="ms ms3 st-fast" :class="{ on: $clicks >= 3 }"><span class="tag sage">Frame 179 → 完整音軌無縫合體</span><i></i></div>
    <div class="prog">
      <i v-for="n in 90" :key="n" :style="{ '--i': n }" :class="n <= [0, 1, 9, 90][$clicks] ? 'on' : (n <= [0, 4, 16, 90][$clicks] ? 'buf' : '')" />
    </div>
    <div class="ms ms2 down st-fast" :class="{ on: $clicks >= 2 }"><i></i><span class="tag terra"><PixelArt name="play" :size="2" :colors="{ k: '#F5EFE2' }" />Frame 18（≈10%）→ 14 軌首塊開播</span></div>
    <div class="legend small muted">
      <span><b class="sw sand"></b>未載入</span><span><b class="sw buf"></b>預載</span><span><b class="sw on"></b>已前進</span><span>1 格 ≈ 2 幀 · 共 179 幀</span>
    </div>
    <div class="stats">
      <div class="stat card st-fast" :class="{ on: $clicks >= 1 }"><b class="display">231 B</b><span class="small soft">第 1 幀即解出完整語系清單</span></div>
      <div class="stat card st-fast" :class="{ on: $clicks >= 2 }"><b class="display terra-t">≈ 10%</b><span class="small soft">掃到第 18 幀就能開播</span></div>
      <div class="stat card st-fast" :class="{ on: $clicks >= 3 }"><b class="display">179 幀</b><span class="small soft">背景續解，拼合完整音軌</span></div>
    </div>
  </div>
  <div class="langs card" :class="{ s1: $clicks >= 1, s2: $clicks >= 2, s3: $clicks >= 3 }">
    <div class="card-head">隱藏語系 · 14 tracks</div>
    <div class="pad">
      <div class="lg-grid"><i v-for="n in 14" :key="n" :style="{ '--i': n }" /></div>
      <p class="small soft state">{{ ['等待掃描…', '清單已解出：14 個語系', '首塊就緒：可切換配音開播', '全部音軌拼合完成'][$clicks] }}</p>
    </div>
  </div>
</div>
</Stage>

<style>
.s10 { display: grid; grid-template-columns: 1fr 260px; gap: 34px; align-items: start; }
.s10 .prog-wrap { position: relative; padding-top: 62px; }
.s10 .prog { display: flex; gap: 2px; border: 2px solid var(--ink); padding: 4px; background: var(--cream); width: fit-content; box-shadow: var(--shadow); }
.s10 .prog i { width: 6px; height: 30px; display: block; background: var(--sand); transition: background .1s steps(1); transition-delay: calc(var(--i) * 8ms); }
.s10 .prog i.buf { background: var(--terra-buffer); }
.s10 .prog i.on { background: var(--terra); }
.s10 .ms { position: absolute; display: flex; flex-direction: column; align-items: flex-start; opacity: 0; transform: translateY(-6px); }
.s10 .ms.on { opacity: 1; transform: none; }
.s10 .ms i { width: 2px; height: 18px; background: var(--ink); margin-left: 3px; }
.s10 .ms1 { top: 8px; left: 6px; }
.s10 .ms3 { top: 8px; right: 0; align-items: flex-end; }
.s10 .ms3 i { margin-right: 6px; }
.s10 .ms2 { top: 104px; left: 70px; transform: translateY(6px); }
.s10 .ms2.on { transform: none; }
.s10 .legend { margin-top: 64px; display: flex; gap: 18px; align-items: center; }
.s10 .legend span { display: inline-flex; align-items: center; gap: 6px; }
.s10 .sw { width: 12px; height: 12px; border: 2px solid var(--ink); display: inline-block; }
.s10 .sw.sand { background: var(--sand); } .s10 .sw.buf { background: var(--terra-buffer); } .s10 .sw.on { background: var(--terra); }
.s10 .stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; margin-top: 28px; width: 732px; }
.s10 .stat { padding: 12px 14px; display: flex; flex-direction: column; gap: 6px; opacity: 0; transform: translateY(10px); }
.s10 .stat.on { opacity: 1; transform: none; }
.s10 .stat b { font-family: var(--font-body); font-size: 30px; line-height: 1; }
.s10 .pad { padding: 14px; }
.s10 .lg-grid { display: grid; grid-template-columns: repeat(7, 1fr); gap: 6px; }
.s10 .lg-grid i { height: 24px; border: 2px solid var(--ink-dash); border-style: dashed; background: var(--cream); display: block; transition: all .2s steps(2); transition-delay: calc(var(--i) * 40ms); }
.s10 .langs.s1 .lg-grid i { border-style: solid; border-color: var(--ink); background: var(--sand); }
.s10 .langs.s2 .lg-grid i { background: var(--terra-buffer); }
.s10 .langs.s3 .lg-grid i { background: var(--sage); }
.s10 .state { margin-top: 12px !important; min-height: 20px; }
</style>

<!--
在串流即時性實測中，藏入 14 國音軌總計佔用 179 幀，但只要掃描第 1 幀就能解出 231 Bytes 的完整語系清單，掃到第 18 幀、也就是約十分之一進度時就能解出首塊音訊提早開播，大幅縮短等待時間。
-->

---
layout: end
---

<Stage>
<div class="ending">
  <div class="card double fin in-rise">
    <h1 class="qa display in-rise d6">Q &amp; A</h1>
    <p class="zh-title in-rise d6">感謝聆聽，歡迎提問<span class="cursor">_</span></p>
    <div class="people in-rise d6">
      <p><span class="role">指導教授</span>李哲瑋</p>
      <p><span class="role">組員</span>李集雋 · 詹皓宇 · 陳宗佑</p>
    </div>
    <p class="thanks display in-rise d6">THANK YOU</p>
  </div>
</div>
</Stage>

<style>
.ending { height: 100%; display: flex; align-items: center; justify-content: center; }
.ending .fin { padding: 40px 56px; text-align: center; box-shadow: var(--shadow-lg); }
.ending h1.qa { font-size: 96px !important; line-height: 1; color: var(--terra); letter-spacing: 6px; text-shadow: 5px 5px 0 var(--ink); }
.ending .cursor { margin-left: 4px; color: var(--terra); animation: qa-blink 1s steps(1) infinite; }
@keyframes qa-blink { 50% { opacity: 0; } }
.ending .zh-title { margin-top: 22px !important; font-size: 24px; color: var(--ink); letter-spacing: 1px; }
.ending .people { margin-top: 22px; display: inline-flex; flex-direction: column; gap: 8px; align-items: flex-start; text-align: left; font-size: 17px; color: var(--ink-soft); }
.ending .role { display: inline-block; min-width: 84px; text-align: center; font-size: 13px; color: var(--on-dark); background: var(--ink-active); border: 2px solid var(--ink); padding: 1px 8px; margin-right: 10px; }
.ending .thanks { margin-top: 18px !important; font-size: 15px; letter-spacing: 4px; color: var(--terra); }
</style>

<!--
總結來說，這套系統結合了低失真可逆隱寫、無損音訊切片與即時解密播放，讓多音軌影音做到藏得隱密、畫質無感、還原一字不差、點擊即可流暢切換。以上是我們的系統介紹，謝謝大家，接下來是 Q&A 時間，歡迎提問。
-->
