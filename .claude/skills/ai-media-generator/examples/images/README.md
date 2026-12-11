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
| `nb3-flow-image-extract-position-drift.webp` | Image Extract 位置跑掉實例(2D View):彩窗層下緣超出地板線 —— **事後查明是曾手動拖動圖層、工具記住位置**;左上另有原圖沒有的羊頭骨(補畫加料) |
| `nb3-flow-image-extract-after-reset-aligned.webp` | 按「重設工具並清除媒體」重跑後:位置正確;本輪分法不同(彩窗留在 Background、火盆+牆上尖角同一層) |

### NB3 — Gemini app 拆層(2026-12-11,使用者;指令「幫我拆層 1.牆壁 2.窗戶 3.柱子 4.火盆」)

| 檔名 | 內容 |
|---|---|
| `nb3-gemini-split-0-original-512.jpg` | 原圖 512×512 |
| `nb3-gemini-split-1-wall.jpg` | 牆壁層 2000×2000:柱子/火盆/彩窗拿掉補磚,**欄杆留在此層**(→ 疊合時被彩窗蓋住) |
| `nb3-gemini-split-2-window.webp` | 窗戶層:彩窗 + 頂部紅窗,石框留在牆壁層(無重複) |
| `nb3-gemini-split-3-pillars.webp` | 柱子層:三根柱子分開、火盆處補畫;**頂部簷口橫條與牆壁層重複** |
| `nb3-gemini-split-4-brazier.webp` | 火盆層:含半透明光暈 |
| `nb3-gemini-split-5-recomposite.webp` | 四層疊回:位置與原圖一致;唯一錯誤 = 窗前欄杆被彩窗蓋住 |
| `nb3-flow-download-png-centered-misplaced.png` | 單層 Download PNG 後在 PS 疊合:每層被置中貼上 → 欄杆跑到中段、柱子上移;原因 = 下載是裁切圖、X/Y 未帶出 |
| `nb3-flow-export-single-layer-fullcanvas.png` | ✅ 正解介面:只開欄杆層眼睛 → Export flattened PNG(1x / PNG),預覽 512×512 透明 |
| `nb3-flow-export-single-layer-result.png` | ✅ 輸出:512×512 整張畫布透明 PNG,欄杆在原位(底部) |
