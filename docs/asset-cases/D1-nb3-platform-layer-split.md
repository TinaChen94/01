# D1 — Nano Banana 3 不同平台測試:哥德牆面拆層(Leonardo / Flow / Gemini)

> 📅 2026-12-11 實測(使用者跑圖,Claude 判讀紀錄)
> 🎯 目的:NB3(2026-12-08 發布)上線後,確認**哪個平台能把一張場景圖拆成可疊回的資產層**,並找出**保住原圖光影**的指令寫法。
> 🧪 素材:同一張 512×512 哥德牆面(磚牆 + 拱門 + 骷髏彩窗 + 頂部紅窗 + 三根柱子 + 窗前欄杆 + 左柱火盆)。
> 🔗 規則已收進 skill:`ai-media-generator/references/nano-banana.md` §3.2.0~3.2.2、`asset-cutout/SKILL.md` §1.3。

![原圖](images/d1-original-512.jpg)

---

## 0. 結論先講

| 用途 | 平台 | 一句話 |
|---|---|---|
| ⭐ **拆資產(按物件分層、要疊得回去)** | **Gemini 網頁版**(gemini.google.com) | 用 §3 定版指令;整張畫布、位置準、三根柱子分得開、alpha 真透明 |
| **2.5D 視差(按前後深度分層)** | Google Flow → Image Extract | 自動按深度拆,✂ 往下拆;512 工作解析度;逐層用 Export flattened PNG |
| 拆層 | ❌ Leonardo | 還是 NB2 舊式單張編輯,只回 1 張、構圖偏移 |
| 像素級跟原圖一樣 | ❌ 任何平台都做不到 | AI 每層都是**重畫**;要一模一樣只能遮罩法(看得到的部分取原圖像素) |

**指令三大教訓(Gemini 四輪實測):**
1. **結構靠逐項點名**:每層含什麼、疊放順序、「沒列到的歸牆壁層」、「同一元素只在一層」、「不要新增原圖沒有的東西」。
2. **顏色寫「跟原圖一樣、不要變得更 X」**;**不要寫「保留紫藍色調 / 保留暖光」** —— 強調什麼特徵,Gemini 就放大什麼(T2 太橘、T3 太紫)。
3. **「512、不要放大」Gemini 不會照做**(T3 給 1024、T4 給 2000)→ 拿掉,PS 自己縮。

---

## 1. 四平台路線對照

| | Leonardo | Flow 聊天代理 | Flow Image Extract | ⭐ Gemini 網頁版 |
|---|---|---|---|---|
| 模型 | NB2 | NB3 | NB3 | NB3 |
| 怎麼拆 | 不會拆 | 照點名物件(代理改寫成 N 次單層萃取) | 自動按**前後深度** | 照點名物件 |
| 層數 | 1 | 3 | 5~7(✂ 可再拆) | 4~5 |
| 解析度 | 跟原圖 | 高 | 512(= 原圖) | 1024~2000 |
| 背景 | 不透明 | **不講就白底** | 透明 | ✅ 真 alpha(webp 實測有透明通道;牆壁層 jpg 當底) |
| 疊回對齊 | ❌ 偏移 | 透明版看似保留 | ✅(逐層 Export flattened PNG) | ✅ |
| 並排三柱 | — | 合一層 | ✂ 分不開(要 Save to Flow Grid 再拆) | ✅ 分開 |
| 主要坑 | 拿掉光源連打光一起改 | 元素重複/遺失 | 單層 Download PNG 丟位置;每次分法不同 | 每層重畫 → 色調/磚塊/線條跟原圖不同 |


### 1.1 Leonardo(NB2)
- 指令「拆層 1.牆壁 2.柱子 3.窗戶」→ 只回 1 張(柱子、窗戶、火盆都拿掉的乾淨牆)。
- 構圖跑掉(下方多灰帶、頂部紅窗消失);火盆拿掉後整張變冷紫 —— **拿掉光源 = 打光一起改**。
- Leonardo 不在 NB3 官方平台名單;已驗證的 Leonardo 配方(B1/B16/SOP AI PBR)照舊。

![Leonardo 拆層:只回 1 張](images/d1-leonardo-split.webp)

### 1.2 Flow 聊天代理
- 第 1 輪:3 層但**白底**、牆壁層被重新裁切置中。第 2 輪加「透明背景 PNG」→ 透明、看似保留原位。
- 代理把指令改寫成逐層萃取(「僅保留柱子…背景為純白」)→ 元素重複(頂部紅窗兩層都有)、沒點名的弄丟(欄杆、地板帶)。

| 第 1 輪(白底) | 第 2 輪(透明) |
|---|---|
| ![](images/d1-flow-chat-split-r1-white.png) | ![](images/d1-flow-chat-split-r2-transparent.png) |

### 1.3 Flow Image Extract(探索工具 → Nano Banana 3 tools)
- 自動按深度切 5 層(後牆 / 拱門牆 / 彩窗 / 柱子+欄杆 / 火盆);同深度合併。
- **✂ = 拆層**(選層 → 拆成 · Front / · Back,同一張畫布一直往下拆);**⅄ = 合併**(Shift 選 2 層以上)。
- 並排同深度(三根柱子)✂ 分不開 → Save to Flow Grid → 另開 Image Extract 再拆(座標 = 父層 + 子層)。
- 「位置跑掉」查到是**手動拖過被工具記住**;「重設工具並清除媒體」後就對齊(但會清掉層,先存)。
- ❌ 單層 **Download PNG** = 裁切小圖、不帶位置,PS 置中貼上 → 疊錯。
  ✅ **只開一層的眼睛 → Export → Export flattened PNG** = 整張畫布透明 PNG、位置正確。
- 拆出的層也會色偏(欄杆變灰、牆偏洋紅、火光溢色變弱)。

| 自動深度分層(爆炸圖) | Remix 再拆:三根柱子分開 | ✂ 同畫布遞迴拆到 7 層 |
|---|---|---|
| ![](images/d1-flow-image-extract-depth-layers.webp) | ![](images/d1-flow-image-extract-remix-pillars.png) | ![](images/d1-flow-image-extract-inplace-split-7layers.png) |

| 位置跑掉(手動拖過被記住) | 重設工具後對齊 | ❌ 單層 Download PNG 置中疊錯 |
|---|---|---|
| ![](images/d1-flow-image-extract-position-drift.webp) | ![](images/d1-flow-image-extract-after-reset-aligned.webp) | ![](images/d1-flow-download-png-centered-misplaced.png) |

| ✅ 只開一層 → Export flattened PNG | 匯出結果(整張畫布、位置正確) |
|---|---|
| ![](images/d1-flow-export-single-layer-fullcanvas.png) | ![](images/d1-flow-export-single-layer-result.png) |

---

## 2. Gemini 四輪指令迭代

| | T1 | T2 | T3 | **T4(定版)** |
|---|---|---|---|---|
| 指令重點 | 一句話 4 層 | 5 層 + 「保留光影」規則 | + 點名地板帶、直條、512 | 顏色改寫成「跟原圖一樣、不要變得更 X」 |
| 輸出尺寸 | 2000 | 2000 | 1024 | 2000 |
| 欄杆在彩窗前 | ❌ 被彩窗蓋住 | ✅ | ✅ | ✅ |
| 平的地板帶 | ✅ | ❌ 透視地磚 + 踢腳線 | ✅ | ✅ |
| 頂部暗色直條 | ✅ | ❌ 消失 | ✅ | ✅ |
| 整體色調 | 偏灰,接近 | 偏暖偏亮 | 偏深偏紫 | **最接近**(灰紫、亮度接近) |
| 火光暖色 | 偏弱 | 太強 | 接近 | 接近(左牆略強) |
| 線條 | 柔 | 銳利 | 銳利 | ⚠️ 最銳利、有顆粒 |

| T1 | T2 | T3 | T4 | 原圖 |
|---|---|---|---|---|
| ![](images/d1-gemini-t1-composite.jpg) | ![](images/d1-gemini-t2-composite.jpg) | ![](images/d1-gemini-t3-composite.jpg) | ![](images/d1-gemini-t4-composite.jpg) | ![](images/d1-original-512.jpg) |

### T1 指令(逐字)
```
幫我拆層 1.牆壁 2.窗戶 3.柱子 4.火盆
```
→ 位置準、三柱分開,但欄杆歸到牆壁層被彩窗蓋住;簷口在柱子層和牆壁層重複。

| 牆壁 | 窗戶 | 柱子 | 火盆 |
|---|---|---|---|
| ![](images/d1-gemini-t1-1-wall.jpg) | ![](images/d1-gemini-t1-2-window.webp) | ![](images/d1-gemini-t1-3-pillars.webp) | ![](images/d1-gemini-t1-4-brazier.webp) |

### T2 指令(逐字)
```
幫我拆層，每層輸出跟原圖一樣大的透明背景 PNG，物件留在原本的位置。

1. 牆壁（含地板、上方簷口、牆上的尖角裝飾；被柱子、窗戶、欄杆、火盆擋住的地方要補畫完整）
2. 窗戶（中央彩繪玻璃窗、頂部紅窗）
3. 欄杆（窗前那一排）
4. 柱子（三根，不含簷口）
5. 火盆（含火焰和半透明的光暈）

疊放順序由後到前：牆壁 → 窗戶 → 欄杆 → 柱子 → 火盆。同一個元素只能出現在一層。

光影與顏色規則（最重要）：
- 原圖看得到的部分，顏色、亮度、飽和度、光影要跟原圖完全一樣，直接沿用原圖，不要重畫、不要調色、不要提亮、不要去光。
- 保留原圖的紫藍色調和暗度。
- 火盆照在牆壁和柱子上的橘色暖光，要留在牆壁層和柱子層上。
- 被擋住、需要補畫的地方，光影和顏色要跟周圍一致，像原本就在那裡。
- 不要新增原圖沒有的東西。
```
→ 欄杆修好、暖光保住;但地板被畫成透視地磚 + 踢腳線、頂部直條消失、整體偏暖。

| 牆壁 | 窗戶 | 欄杆 | 柱子 | 火盆 |
|---|---|---|---|---|
| ![](images/d1-gemini-t2-1-wall.jpg) | ![](images/d1-gemini-t2-2-window.webp) | ![](images/d1-gemini-t2-3-railing.webp) | ![](images/d1-gemini-t2-4-pillars.webp) | ![](images/d1-gemini-t2-5-brazier.webp) |

### T3 指令
= T4 結構,但「規則」第 2、3 條是:
```
- 原圖看得到的部分要照原圖複製，顏色、亮度、飽和度、光影、線條都不要改，不要重畫、不要調色、不要提亮、不要去光。
- 保留原圖的紫藍色調，以及火盆照在牆壁、左柱、欄杆上的橘色暖光。
```
→ 結構全對,但「保留紫藍色調」被放大 → 整體偏深偏紫。(輸出 1024)

| 牆壁 | 窗戶 | 欄杆 | 柱子 | 火盆 |
|---|---|---|---|---|
| ![](images/d1-gemini-t3-1-wall.jpg) | ![](images/d1-gemini-t3-2-window.webp) | ![](images/d1-gemini-t3-3-railing.webp) | ![](images/d1-gemini-t3-4-pillars.webp) | ![](images/d1-gemini-t3-5-brazier.webp) |

### ⭐ T4 指令(定版,逐字)
```
請把這張圖拆成 5 個圖層，每層各輸出一張圖。

輸出規格：
- 每張都跟原圖一樣是 512×512，不要放大、不要裁切、不要改構圖。
- 透明背景 PNG，物件留在原圖的同一個像素位置，5 張疊起來要跟原圖一模一樣。

圖層（由後到前）：
1. 牆壁：磚牆、中央拱門、左右兩側的小拱窗、牆上的橘色角狀裝飾、上方簷口、頂部紅窗兩側那排暗色直條、底部那條平的灰色地板帶。被窗戶、欄杆、柱子、火盆擋住的牆要補畫完整，延續周圍的磚塊和光影。
2. 窗戶：中央骷髏彩繪玻璃窗、頂部紅窗（只要玻璃部分，石框留在牆壁層）。
3. 欄杆：窗前那一排欄杆，被柱子擋住的段落要補完整。
4. 柱子：三根柱子（左柱、中柱、右側細柱），從柱頭到柱底，不含上方簷口；左柱被火盆擋住的部分要補完整。
5. 火盆：火盆、火焰和半透明的光暈。

規則：
- 每個元素只能出現在一層，沒列到的東西一律歸牆壁層。
- 原圖看得到的部分要照原圖複製，顏色、亮度、對比、飽和度都跟原圖一樣，不要變得更暗、更紫、更飽和，也不要變得更銳利。
- 火盆的橘色暖光，強度和範圍跟原圖一樣，不要加強、不要擴大。
- 補畫的地方只延續周圍原本的樣子，不要新增原圖沒有的東西：地板不要畫透視地磚或踢腳線，不要加新的裝飾。
```
> 「512×512 不要放大」實測無效(輸出 2000),留著無害;換別張圖時改成該圖尺寸或刪掉。

T4 五層(2000×2000;窗戶/欄杆/柱子/火盆為 RGBA webp 真透明,牆壁 jpg 當底):

| 牆壁 | 窗戶 | 欄杆 | 柱子 | 火盆 |
|---|---|---|---|---|
| ![](images/d1-gemini-t4-1-wall.jpg) | ![](images/d1-gemini-t4-2-window.webp) | ![](images/d1-gemini-t4-3-railing.webp) | ![](images/d1-gemini-t4-4-pillars.webp) | ![](images/d1-gemini-t4-5-brazier.webp) |

**T4 殘留差異(prompt 修不掉):**
1. 線條比原圖硬、磚面有顆粒(放大到 2000 時重畫)→ 縮回原尺寸大多消失;大尺寸用 PS 高斯模糊 0.3~0.5 px 或「減少雜訊」柔化。
2. 磚塊排列和原圖不是同一塊(重畫必然)。
3. 左牆橘光略強。

---

## 3. 換別張圖怎麼套用(模板)

```
請把這張圖拆成 N 個圖層，每層各輸出一張圖。

輸出規格：
- 透明背景 PNG，跟原圖一樣的畫布大小與構圖，物件留在原圖的同一個像素位置，N 張疊起來要跟原圖一模一樣。

圖層（由後到前）：
1. 〔背景層〕：〔逐項列出所有背景元素,包含容易被忽略的小東西:裝飾、地板帶、邊框…〕。被〔前景物件〕擋住的地方要補畫完整，延續周圍的紋理和光影。
2. 〔物件 A〕：〔範圍;寫清楚框/邊緣歸哪層〕。
3. 〔前後交錯的物件,單獨一層〕：被〔誰〕擋住的段落要補完整。
…
N. 〔光源物件〕：〔本體 + 光暈〕。

規則：
- 每個元素只能出現在一層，沒列到的東西一律歸〔背景層〕。
- 原圖看得到的部分要照原圖複製，顏色、亮度、對比、飽和度都跟原圖一樣，不要變得更暗、更〔原圖主色〕、更飽和，也不要變得更銳利。
- 〔光源〕的〔顏色〕光，強度和範圍跟原圖一樣，不要加強、不要擴大。
- 補畫的地方只延續周圍原本的樣子，不要新增原圖沒有的東西：〔上次 AI 自己加的東西,點名禁止〕。
```

**寫法要點**
- 「更〔原圖主色〕」:原圖偏紫就寫「不要變得更紫」,偏綠就寫「不要變得更綠」。
- 前後交錯的元素(窗前欄杆)一定要獨立成層 + 寫疊放順序,否則會被前一層蓋住。
- 跑壞的地方(地板、直條)下一輪**點名禁止 / 點名保留**,比加形容詞有效。

## 4. 驗收 checklist

- [ ] 疊回原圖,前後關係對(交錯元素在正確的層之間)
- [ ] 沒有元素消失(對照原圖逐項點)、沒有元素重複(關掉上層看下層)
- [ ] 沒有原圖沒有的東西(地板花樣、裝飾、支架)
- [ ] 整體亮度/色相跟原圖並排比;差太多 → PS「符合顏色」(來源 = 原圖)
- [ ] 透明層真的有 alpha(PS 看棋盤格;jpg 一定沒有)
- [ ] 尺寸:Gemini 會自己決定(1024/2000),疊之前統一縮放

## 5. 還沒做 / 下一步

- [ ] **遮罩法**(像素級一致):AI 層只當遮罩 + 補畫,看得到的部分取原圖像素 —— 需要時再寫 `tools/` 腳本。
- [ ] Flow Image Extract 的 Upscale layer 倍率、是否重畫;Export 2x/4x 是否重畫。
- [ ] 換第二張圖(不同主題/色調)跑 §3 模板,驗證通用性。
- [ ] 拆好的層進引擎做 2.5D 視差實測。

## 日後怎麼再用

- 說「**照 D1**」「**D1 拆層**」「**Gemini 拆層**」「**NB3 拆層模板**」→ 讀本檔 §3 模板 + §4 checklist,替換成新圖的元素清單後給你完整指令。
- 說「**照 D1 用 Flow**」→ 走 §1.3 Image Extract 流程(✂ 拆、Export flattened PNG 匯出)。

## 相關連結

**本案例相關檔案(main)**
- 案例索引(D 群):[README.md](README.md)
- NB3 skill 說明(§3.2.0~3.2.2 拆層實測與定版指令):[nano-banana.md](../../.claude/skills/ai-media-generator/references/nano-banana.md)
- 模型版本表:[model-picker.md](../../.claude/skills/ai-media-generator/references/model-picker.md)
- asset-cutout skill(§1.3 NB3 拆層模式):[SKILL.md](../../.claude/skills/asset-cutout/SKILL.md)
- skill 更新紀錄(1.9.0~1.10.0):[CHANGELOG.md](../../.claude/skills/ai-media-generator/CHANGELOG.md)
- 統計表:[STATS.md](../STATS.md)
- 測試圖:`images/d1-*`

**修改紀錄**
- 開發分支 commit:https://github.com/TinaChen94/01/commits/claude/trusting-dirac-fpfem8
- 推上 main 的差異:https://github.com/TinaChen94/01/compare/032f026...41e0bd8

**外部參考**
- NB3 案例庫(EvoLink):https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-usecases-library
- 案例庫簡中 README:https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-usecases-library/blob/main/README_zh-CN.md
- Google 官方 NB3 文章(2026-12-08):https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/

**原始對話**
- https://claude.ai/code/session_01W4Q9GjvJVGKToxLnc8AQ2S
