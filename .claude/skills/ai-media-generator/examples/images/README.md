# examples 圖片

各 B 系列案例的輸入/輸出圖。命名慣例:`<案例編號>-<用途>.png`

## B2 — 青銅武將像合成進場景

| 檔名 | 內容 |
|---|---|
| `B2-scene-forest.jpg` | 輸入場景圖:暖陽森林空地 |
| `B2-scene-swamp.png` | 輸入場景圖:冷霧枯林 |
| `B2-object-statue.png` | 輸入物件圖:青銅忿怒武將坐像(去背/灰底) |
| `B2-out-forest.png` | 輸出:暖陽森林版 |
| `B2-out-swamp.png` | 輸出:冷霧長苔版 |

## NB3 — 平台對照實測

| 檔名 | 內容 |
|---|---|
| `nb3-leonardo-layer-split-test.webp` | 2026-12-11 使用者實測:Leonardo 輸入哥德牆面(右)+ 指令「拆層 1.牆壁 2.柱子 3.窗戶」→ 只回一張(左)= 只做了「乾淨牆面」層;柱子/窗戶層沒出、無透明、構圖偏移(下方灰帶、頂部紅窗消失)、拿掉火盆後整張冷掉。證明 Leonardo 不具 NB3 拆層,拆層要走 Gemini / Flow。見 `references/nano-banana.md` §NB3 |
| `nb3-flow-chat-split-r1-white.png` | Flow 聊天代理第 1 輪:「拆層 1.牆壁 2.柱子 3.窗戶」→ 3 張,**預設白底**;代理把指令改寫成「僅保留…移除其他元素,背景為純白」逐層萃取;牆壁層被重新裁切、窗洞變白洞 |
| `nb3-flow-chat-split-r2-transparent.png` | 第 2 輪加「給我透明背景 PNG檔」→ 3 張透明層,位置看起來保留;但頂部紅窗、小拱窗框**重複出現在兩層**,欄杆/地板帶遺失 |
| `nb3-flow-image-extract-depth-layers.webp` | Flow「Image Extract」工具:自動按**深度**拆 5 層(後牆 / 拱門 / 彩窗 / 柱子+欄杆 / 火盆),**工作解析度 512**,每層裁切 + X/Y 座標 |
| `nb3-flow-image-extract-remix-pillars.png` | 遞迴拆法 A:柱子+欄杆層 Save to Flow Grid → 再跑 Image Extract → 三根柱子 + 欄杆分開(但另開 Remix 專案) |
| `nb3-flow-image-extract-inplace-split-7layers.png` | 遞迴拆法 B(推薦):同一畫布選層按 ✂(拆層)→ 拆成「· Front / · Back」,一路拆到 7 層;並排同深度的三根柱子分不開。(⅄ 是合併) |
| `nb3-flow-image-extract-position-drift.webp` | Image Extract 位置跑掉實例(2D View):彩窗層(190×447)下緣超出地板線、窗型變窄;左上多出原圖沒有的羊頭骨;與前一輪各層尺寸不同(不可重現) |
