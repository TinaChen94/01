# Nano Banana — Google Gemini Flash Image 家族

**定位：** Google 的原生多模態圖像生成/編輯模型，**「Nano Banana」是代號**。2026 時點主要版本：
- **Nano Banana** = Gemini 2.5 Flash Image (2025-08 發布)
- **Nano Banana 2** = Gemini 3.1 Flash Image (2026-02-26 發布)
- **Nano Banana Pro** = Gemini 3 Pro Image (旗艦)
- **Nano Banana 2.1 / 2 Lite** = 2026 下半年中間版(只見於社群比較案例,官方規格未查證)
- 🆕 **Nano Banana 3** = 2026-12-08 發布,目前 Google 最新圖像模型 → **先讀下方 §🆕 Nano Banana 3**

**為什麼值得一個獨立 reference：** 它在 **文字渲染** 和 **角色一致性 (最多 5 人不用 fine-tune)** 這兩項目前領先市場，並且是 Flow 官方 UI、Gemini App、Google Search、Vertex AI 裡可直接呼叫的唯一 Google 原生圖像模型。

> 📌 本檔 §核心特色 以下多數內容寫於 NB2 / Pro 時期,仍適用(prompt 公式、編輯 mindset、物件合成模板)。
> NB3 新增的能力、平台差異、新寫法、陷阱 → 全在下一節。

---

## 🆕 Nano Banana 3(2026-12-08 發布)

> 來源分級:**【官方】** = Google Blog 2026-12-08〈Nano Banana 3 brings precise creative control〉+〈Bringing Nano Banana 3 to Google Flow〉;
> **【實測】** = 有數據的第三方實測(EvoLinkAI `nano-banana-live2d` skill 測試紀錄);
> **【社群】** = EvoLinkAI/Awesome-Nano-Banana-3-usecases-library 案例卡(#編號),單一作者觀察,**落 SOP 前須自測**。

### 3.1 官方能力一覽【官方】

| 能力 | 內容 | 對遊戲美術的意義 |
|---|---|---|
| **物件隔離** | 點一下 / 塗鴉圈選 / 文字描述 → 抓出物件像素邊界,只改它,「rest of the scene completely untouched」 | 區域編輯(B4/B15/B16)不用再靠長鎖句守範圍 |
| **拆圖層** | 平面圖 → 背景 / 物件 / 文字 分層,**被遮住的部分自動補畫** | 概念圖拆資產(A1)、場景摳圖(B16)一步到位 |
| **原生透明** | 直接生成透明 PNG,或從既有圖摳主體 | asset-cutout 可少一道 matting |
| **HEX 改色 / 指定字體** | `recolor ... to #4D443A`、用字體名改字 | 色票鎖色(B16)有官方支援,但見 §3.5 陷阱 |
| **SVG 輸出**(API / Flow) | 文字可編輯;陰影、倒影、貼曲面的標籤會隨場景調整 | UI / 招牌 / logo 類資產 |
| **多輪一致性** | 一步步改,構圖其餘維持 | 編輯鏈可比 NB2 長(仍建議短,見 §3.4) |
| **解析度** | **原生只有 1K / 2K**,可放大到 4K / 8K | 4K 背景仍是「生成 → 放大」兩段(B1 邏輯不變) |
| **參考圖** | 最多 **14 張**(Flow 文) | 套圖量產(B13)、風格 DNA(B10) |
| **Style Packs**(Flow) | 預設美術風格包,可重複套 | 系列一致性 |
| **整合** | Adobe、Figma Weave、Comfy、**Unreal Engine**(陸續推出) | B7 用 UE 5.5,留意 UE 整合上線 |
| 浮水印 | 全部輸出帶 SynthID + C2PA | 商用交付注意 |

⚠️ 官方文**沒提** depth / normal / segmentation 感知圖 —— 那是 AI Studio 指南與社群挖出的用法(#237、#196),見 §3.6。

### 3.2 平台路線:同叫 Nano Banana,能力差很多

| 路線 | 平台 | 能做什麼 | 用在 |
|---|---|---|---|
| **舊式單張編輯** | **Leonardo**(NB2,配合 Universal Upscaler)| 一次請求 = 一張圖;**無拆層、無原生透明**;creativity / Style None 可控 | **所有已驗證配方**(B1/B2/B4/B5/B13/B15/B16、SOP AI PBR)— 照舊,不換 |
| **NB3 完整能力** | ⭐ **Gemini 網頁版**(gemini.google.com;拆資產實測最佳,見 §3.2.0)、**Google Flow**(影像編輯器 + 8 個 Flow Tools:拆層、SVG 萃取、文字處理;批次編輯 ≤5 張;進階功能需 AI Pro/Ultra;**編輯器與 Tools 只有網頁版**)、**Gemini app**、**AI Studio / Gemini API**(付費)、Antigravity | 拆層、物件隔離、透明、SVG、HEX | 新任務 / 拆層 / 透明資產;舊配方的「NB3 替代步驟」先 A/B 再採用 |

**實測證據(2026-12-11,使用者):** Leonardo 輸入哥德牆面 + 「拆層 1.牆壁 2.柱子 3.窗戶」→ **只回 1 張**(= 乾淨牆面);柱子/窗戶層沒出、無透明、**構圖偏移**(下方多灰帶、頂部紅窗消失)、拿掉火盆後**整張打光變冷**。圖:`examples/images/nb3-leonardo-layer-split-test.webp`。
→ 在 Leonardo 上要「拆層」只能**一層一請求**(①「移除柱子與窗戶」得乾淨牆 ②「只畫出柱子,置於 #808080 純灰底」…),且每張都要檢查構圖有沒有跑。

#### 3.2.0 拆層路線結論(2026-12-11 實測,同一張 512×512 哥德牆面)【實測】

| | Leonardo | Flow 聊天代理 | Flow Image Extract | ⭐ **Gemini 網頁版** |
|---|---|---|---|---|
| 指令 | 拆層 1.牆壁 2.柱子 3.窗戶 | 同左(+透明背景 PNG) | 工具自動 | **幫我拆層 1.牆壁 2.窗戶 3.柱子 4.火盆** |
| 層數 | 1 | 3 | 5~7(按深度) | 4(按物件) |
| 解析度 | 跟原圖 | 高(~6 MB) | 512(= 原圖) | **2000×2000(約 4×)** |
| 畫布 | — | 透明版看似整張 | 裁切 + X/Y | **整張畫布,直接疊** |
| 對齊 | 偏移 | 透明版看似保留 | ✅ 對齊(逐層用 Export flattened PNG;別用單層 Download) | **✅ 疊回與原圖一致** |
| 並排柱子 | — | 合在一層 | ✂ 分不開 | **✅ 三根分開** |
| 主要問題 | 不能拆層 | 白底預設、元素重複/遺失 | 512、分法每次不同 | 欄杆歸錯層、簷口重複 |

**→ 拆資產首選 Gemini 網頁版**(指令短即可);要 2.5D 深度分層再考慮 Flow Image Extract。

**Gemini 實測細節**
- 四層都是 2000×2000 整張畫布,物件留在原位;疊回去位置與原圖一致(柱子、彩窗、火盆、紅窗、牆上尖角都對)。
- 被拿掉的物件後方都補畫(柱子/彩窗位置補成磚牆、火盆位置補成柱身);火盆的暖光仍留在柱子上(烘在畫裡的光不會跟著拆走)。
- 放大到 2000 時線條被重畫得更清楚(骷髏、窗花),風格一致。
- ❌ **欄杆歸錯層**:欄杆被放在牆壁層(最後面),疊合時彩窗蓋住了窗前的欄杆;牆壁層窗位已補磚,也不能靠調層序解決。
  → 前後交錯的元素要**單獨點名成一層**,並說明疊放順序。
- ⚠️ 頂部簷口橫條在柱子層與牆壁層重複:靜態疊看不出,做視差時會變兩條。
- 待確認:各層是否真透明(JPG 一定沒有 alpha)。

**→ 已實跑四輪,定版見 §3.2.2**(T1 = 上面這句一行指令)。

#### 3.2.2 Gemini 拆層定版指令(D1 四輪迭代)【實測】

完整四輪對照、逐字指令、疊合圖:`docs/asset-cases/D1-nb3-platform-layer-split.md`。

| | T1 一行 | T2 +保留光影 | T3 +點名地板/直條 | **T4 定版** |
|---|---|---|---|---|
| 欄杆在彩窗前 | ❌ | ✅ | ✅ | ✅ |
| 平地板帶 / 頂部直條 | ✅ | ❌ 透視地磚、直條消失 | ✅ | ✅ |
| 色調 vs 原圖 | 接近偏灰 | 偏暖偏亮 | 偏深偏紫 | **最接近** |
| 輸出 | 2000 | 2000 | 1024 | 2000 |

**三條規則**
1. **結構靠逐項點名**:每層含什麼(含小元素:地板帶、裝飾、直條)、疊放順序、「沒列到的歸背景層」、「同一元素只在一層」、前後交錯元素(窗前欄杆)獨立一層、點名禁止上一輪 AI 自己加的東西(透視地磚、踢腳線)。
2. **顏色寫「跟原圖一樣、不要變得更 X」**(X = 原圖主色、暗、飽和、銳利);光源寫「強度和範圍跟原圖一樣,不要加強、不要擴大」。
   ❌ **不要寫「保留紫藍色調」「保留暖光」** —— 強調什麼特徵,Gemini 就放大什麼。
3. **尺寸指令無效**(要 512 給 1024/2000)→ 不靠它,疊之前自己統一縮放。

**定版模板**(〔〕換成新圖內容)
```
請把這張圖拆成 N 個圖層，每層各輸出一張圖。
輸出規格：
- 透明背景 PNG，跟原圖一樣的畫布大小與構圖，物件留在原圖的同一個像素位置，N 張疊起來要跟原圖一模一樣。
圖層（由後到前）：
1. 〔背景層〕：〔逐項列出所有背景元素〕。被〔前景物件〕擋住的地方要補畫完整，延續周圍的紋理和光影。
2. 〔物件〕：〔範圍;框/邊緣歸哪層寫清楚〕。
3. 〔前後交錯的物件〕：被〔誰〕擋住的段落要補完整。
N. 〔光源物件〕：〔本體 + 光暈〕。
規則：
- 每個元素只能出現在一層，沒列到的東西一律歸〔背景層〕。
- 原圖看得到的部分要照原圖複製，顏色、亮度、對比、飽和度都跟原圖一樣，不要變得更暗、更〔原圖主色〕、更飽和，也不要變得更銳利。
- 〔光源〕的〔顏色〕光，強度和範圍跟原圖一樣，不要加強、不要擴大。
- 補畫的地方只延續周圍原本的樣子，不要新增原圖沒有的東西：〔點名禁止〕。
```

**殘留(prompt 修不掉)**:每層都是重畫 → 磚塊排列不同、線條偏硬有顆粒(縮回原尺寸大多消失;或 PS 高斯 0.3~0.5 px)。顏色再拉近 → PS「符合顏色」(來源 = 原圖);**像素級一致只能遮罩法**(看得到的部分取原圖像素,AI 層只當遮罩 + 補畫,未實作)。
**透明**:實測 Gemini 的物件層為 RGBA webp(真 alpha);背景層給 jpg,當最底層即可。

#### 3.2.1 Flow 拆層實測(2026-12-11,使用者,同一張哥德牆面)【實測】

Flow 有**兩條拆層路線**,用途不同:

| | **A. 聊天代理**(專案內直接打指令) | **B. Image Extract 工具**(探索工具 → Nano Banana 3 tools) |
|---|---|---|
| 怎麼切 | 照你**點名的物件** | 自動按**前後深度**(「separate into editable 3D depth layers」) |
| 能控分組 | ✅ 能(但要寫層歸屬規則) | ❌ 同深度自動合併;靠 ✂ 遞迴拆補 |
| 背景 | **不講就白底**;要寫「透明背景 PNG」 | 透明 |
| 解析度 | 高(下載 PNG ≈ 6 MB) | **工作解析度 512**;每層有 **Upscale layer**(倍率待確認) |
| 位置 | 第 2 輪(透明)看起來保留原位;第 1 輪(白底)被重新裁切 | 每層裁切成小圖 + X/Y 座標(相對父層) |
| 適合 | **拆資產**(A1、B16 柱子/窗戶單拿) | **2.5D 視差背景**(B10/B11 引擎場景、前景遮擋層) |

**A. 聊天代理的行為與坑**
- 代理會把「拆層 1.牆壁 2.柱子 3.窗戶」**改寫成 N 次單層萃取**(卡片標題:「拆層:僅保留圖片中的柱子結構,移除其他元素,背景為純白」/「Isolate columns from image」)。
- 坑:同一元素**重複出現在兩層**(頂部紅窗、小拱窗框);**沒點名的元素會遺失或亂分**(欄杆、地板帶不見;火盆被併進柱子層)。
- 解法 = 寫「層歸屬規則」:
```
拆層，輸出 4 張透明背景 PNG。每張都維持原圖的畫布大小、構圖，以及每個物件的像素位置（疊回去要能和原圖完全對齊）：
1. 牆壁：牆面、拱門、地板、上方紅色窗列；被柱子和欄杆遮住的牆面要補畫完整；窗洞保持透明。
2. 柱子：三根柱子（不含火盆）。
3. 窗戶：中央彩繪玻璃窗（含石框）、右側小拱窗框。
4. 前景：火盆與火焰、窗前欄杆。
沒點名的元素一律歸第 1 層；同一個元素只能出現在一層；不要新增原圖沒有的東西；保持原本的打光與顏色。
```
(此版本尚未實跑,跑過後更新結果)

**B. Image Extract 的同畫布遞迴拆法(推薦流程)**
```
原圖 → Image Extract(自動分出幾個深度層;欄杆、火盆都抓得到)
     → 選某一層 → 按 Layers 面板的 ✂(Split "…" into smaller layers)→ 原地拆成「<層名> · Front / · Back」(一次一層,可一路往下拆)
     → 並排、同深度的物件(如三根柱子)✂ 按深度切分不開 → Save to Flow Grid → 另開 Image Extract 再拆(已驗證可分開三根柱子)
     → 拆太碎 → Shift 選 2 層以上按 ⅄(Select 2 or more layers to merge)合併
     → 需要的層 → Upscale layer → 逐層 Export flattened PNG(只開該層眼睛;整張畫布、位置正確)
```
- 實測結果:5 層 → 遞迴後 **7 層**(火盆 / 柱子 / 欄杆 / 前牆拱框 / 後拱窗框 / 彩窗 / 後牆+紅窗),構成完整 2.5D 視差組。
- 每層面板:Replace image、**逐層 prompt 編輯**、版本(v1…)、Position X/Y、Scale、Opacity、Feather、Upscale layer;畫布有 Depth 滑桿、Explode / 2D View。
- 單層選單:**Save to Flow Grid**(存回 Flow 再加工)/ **Download PNG**。
- 工具可 **Remix**:開「Tool 建構工具」(含程式碼分頁),可用文字要求改工具本身,例如:「Export 加選項:每層輸出成跟原畫布一樣大的透明 PNG(物件留在原位),打包 ZIP」(未實測)。
- ⚠️ 位置是**相對父層**:另開 Remix 再拆時,原畫布座標 = 父層 X/Y + 子層 X/Y;同畫布 ✂ 拆不用自己算。
- ✅ **逐層匯出正解(實測)**:**只開要的那一層的眼睛、其他層全關 → Export → Export flattened PNG → Download**
  → 輸出**跟原畫布一樣大(512×512)的透明 PNG,物件在原位**,直接疊就對齊(欄杆在底部,位置正確)。
  - 面板選項:縮放 **1x**(下拉可能有 2x/4x,待確認是否 AI 重畫)、格式 PNG、Save to Flow Grid / Download、預覽顯示尺寸。
  - Canvas Color 方框不勾 = 透明底;勾了會鋪色(預設 #000000)。
  - 每層重複一次:開一層 → Export → 下載 → 換下一層。
  圖:`examples/images/nb3-flow-export-single-layer-fullcanvas.png`(介面)、`nb3-flow-export-single-layer-result.png`(輸出)。
- ❌ 別用單層的 **Download PNG**:那是裁切後的小圖(如 512×88、477×418),**X/Y 不會帶出來**,丟進 PS 會被置中貼上 → 疊錯
  (欄杆跑到中段、柱子上移;數字與置中公式 (畫布−圖)/2 吻合)。圖:`nb3-flow-download-png-centered-misplaced.png`。
- 補畫加料實例:火盆層補出原圖沒有的細支架(火盆在柱子前,AI 補畫被擋部分時自加)。
- ⚠️ **位置跑掉 → 先懷疑「手動拖過、被工具記住」**(實測更正):曾看到彩窗層超出地板線,
  原因是使用者在 2D View 不小心拖動過圖層,**工具會保存位置狀態**;按右上「重設工具並清除媒體」重跑後位置就正確。
  AI 重生成造成的偏移目前**未證實**(另一輪出現過一次原圖沒有的羊頭骨,屬補畫加料,非位置問題)。
  - **拆完先鎖層**(每層的鎖頭圖示),避免誤拖。
  - 單層跑掉 → 用該層 Position 旁的 **Reset** 只重設那一層;
    「重設工具並清除媒體」會**連拆好的層一起清掉**,用前先 Save to Flow Grid。
  - 判斷一律切 **2D View**(爆炸圖斜角有前後視差,會看錯)。
  - 每跑一次各層的分法與尺寸都不同(不可重現):例如彩窗這輪獨立成層、下一輪留在 Background。
  - 仍對不齊時:原圖當 50% 參考層逐層用 X/Y、Scale 對齊;或遮罩法(拆出層只當 alpha,去原圖切像素,未實測)。
  圖:`examples/images/nb3-flow-image-extract-position-drift.webp`(拖動後)、`nb3-flow-image-extract-after-reset-aligned.webp`(重設重跑後對齊)。
- 按鈕對照(工具提示文字):**✂ = 拆層**、**⅄ = 合併**(需選 2 層以上)、+ = 新增層。
- 待確認:Upscale layer 倍率與是否重畫細節、Export 的 2x/4x 是否重畫、並排物件能否在同畫布內分開(例如對該層下逐層 prompt)。

圖:`examples/images/nb3-flow-*.png/webp`(說明見 `examples/images/README.md`)。

### 3.3 NB3 提示詞積木(逐字可貼,英文 prompt 較穩)

**① 對齊守句** —— 所有拆層 / 透明萃取 / 局部編輯都加在最前面【實測】
```
Keep the exact same canvas size, framing, scale and pixel positions as the input image.
Do not re-frame, zoom, crop or move anything. Output a true transparent background (RGBA).
```

**② 拆層(Flow / Gemini)**
```
[① 對齊守句]
Split this image into separate layers, one PNG per layer, each on a true transparent background:
1) the wall and floor background — fill in everything that was hidden behind the pillars and window;
2) the pillars only;
3) the stained-glass window only.
Keep the original lighting, colors and texture of every layer. Do not add anything that is not in the original.
```
- 中文一句「把這張圖拆成圖層」也能動(#4、#30),但**點名層 + 補畫指令 + 不准加料**較可控。

**③ 整張重畫只改 X → 差分切層**【實測】(比「只畫 X」穩:只畫 X 有 2/3 次整張重畫;改整張只改 X 對齊 3/3)
```
Edit the full image. Change ONLY [the torch: turn its flame off / the pillar: remove it].
Keep everything else pixel-identical: same framing, lighting, colors and details.
```
→ 原圖與結果做差分,變化大的像素 = 該元素層(含影子、受光)。社群用同法做「可單獨開關的燈光層」:
`この灯りだけ消して、ほかは何も変えないで`(#460,一次關一盞)。

**④ 小區域先裁切放大**【實測】:目標在原圖很小(如頭部 ~330 px)時,直接在全圖萃取會被擅自放大重構圖(對齊誤差 30,正常 2–8);
**先裁切 → 放大到 2K → 萃取 → 縮回原座標**,誤差降到 7.9、細節解析度約翻倍。= B2 的 Crop-Gen-Paste,現有數據佐證。

**⑤ 前景遮擋層 / 就地資產**(取自 Google parallax skill 配方)
```
Matching the exact lighting, color temperature and atmospheric haze of the reference image:
a close-up foreground [stone arch / tree trunk] anchored along the [left] edge and bleeding off the frame,
leaving the remaining 72-78% of the frame completely empty and transparent.
Crisp natural silhouette, dark ambient shadows, no white rim light, isolated on a transparent background, RGBA PNG.
```
- `no white rim light` = 去背資產最常見穿幫(白色輪廓光)的解藥。
- 「留 X% 空白透明」跟 B8 的尺寸錨定同邏輯:用畫面比例鎖大小。

**⑥ 一次只改一件事**(#308):每輪一個改動、顏色寫 HEX、不改的細節**點名鎖住**;要多處改就多輪,不要一句塞滿。

### 3.4 品質與驗收【實測 / 社群】

- **剪影鎖**:補畫被遮部分時會自己加料(雙馬尾角色後髮層多畫出整片鬃毛,被剪掉 97,000 px)。
  → 先要一張「整體剪影」層,其他層一律用它的 alpha 裁切。
- **量化驗收**(Live2D skill 標準):每層與原圖的對齊色差 ≤ 12(正常 1–8);所有層疊起來蓋不到的破洞 < 1.2%;疊回去與原圖差異 1–2.5/255。
- **局部編輯保留率**:改兩物件後 99.3% 像素不變(#208);連改 5 次亮度色彩不跑(NB2 會變暗,#346);
  但連改 20–50 輪仍會累積漂移(#63、#65)→ **先把資產隔離,打光留最後一 pass**(= B5「鏈要短」)。
- **透明成功率**:60 次有 3 次沒給透明(四角不透明)→ 收到後一定檢查 alpha。

### 3.5 陷阱(必看)

| 陷阱 | 來源 | 對策 |
|---|---|---|
| **寬畫布一要求透明就變正方形** | 社群 #404 | 生成後檢查尺寸;要寬幅就先出不透明寬圖,再拆層/摳圖 |
| **棋盤格是畫出來的假透明** | 社群 #230、#325 | 檢查 alpha 通道,別看預覽 |
| **拆層後飽和度偏高** | 社群 #421 | 拆完對原圖做 Match Color / PS 校色 |
| **HEX 要求 ≠ 取樣值** | 社群 #392 | HEX 只當方向,最終色歸 PS(B5、B16 規則不變) |
| **拆層有缺細節、對不齊** | 社群 #352(遊戲畫面拆 6 層) | 疊回原圖比對;用 ① 對齊守句 + §3.4 驗收 |
| **髮絲 / 耳朵等細邊** | 社群 #46、#336 | 細邊仍可能要手修或 matting 補 |
| **Leonardo 沒有 NB3 能力** | 使用者實測 | 見 §3.2 |

### 3.6 感知圖(depth / normal / segmentation)—— 待驗證,先別改規則

- 可用一句話要:「extract segmentation, depth and normal maps」(#237 AI Studio 指南、#196 一次出 5 種、#385 四個 render pass)。
- 社群評價:**離線用可以、仍有小誤差**(#351);有人拿 Depth Anything V2 當基準比對(#250)。
- 本 repo 規則 **「AI 畫的深度圖不可信」(B2)、「normal 一律從 height 派生」(SOP AI PBR)維持不變**,
  直到用同一張 B2 地面做過 NB3 vs 程序派生的 A/B。

### 3.7 案例 → NB3 可替代步驟(案例檔本身不改;實測成功才回寫案例)

| 案例 | 現行做法(Leonardo / NB2,已驗證) | NB3 可替代步驟(待測) |
|---|---|---|
| **A1** 拆概念圖 / 去背 | 逐件 extract + matting | Flow 拆層 + 原生透明;加剪影鎖 |
| **A13** 烘貼圖 | 正面正交圖 → 程式烘進 UV | 社群有「直接看 UV 展開圖畫貼圖」(#369、#339),預期接縫/拉扯較差 → 只做 A/B,不取代 |
| **B1** 4K 放大 | Universal Upscaler 2× + NB2 細節 pass | NB3 原生 2K → Flow 放大 8K;比細節保真 |
| **B2** 灰盒 → 地面 | 貼材質灰盒管線 | 社群「Godot 灰盒對齊 8K 背景板 + 前景遮擋層」(#376)= 相機固定關卡的另一條路(B6/B7 已鎖相機) |
| **B4** 套圖變體 | 區域編輯鏈 | 物件隔離 + 批次編輯 5 張 |
| **B5** 雪地主題 | 三檔位 prompt | 用法線圖算「朝上面」遮罩控制積雪(#358 雪只落在平的階梯面) |
| **B8** 就地生成障礙物 | 紅圈定位 + 整包光影對齊 | 整張生成 → **差分切層**(③),拿到含影子的透明層 |
| **B12 / 打光 SOP** | 紅圈搬光源 | 一次關一盞燈 → 差分得光源層(#460) |
| **B13** 風格化量產 | v4.2 + 色票板 | 14 張參考圖 + Style Packs |
| **B16** 柱子三視圖 / 摳圖去光 | 雙圖設計 + 逐項點名刪 + PS | 摳圖改 Flow 物件隔離;三視圖「先中性姿勢再三視」(#45)已與 B16 一致 |
| **SOP AI PBR** | 去光 → PBR,normal 由 height 派生 | 透明貼花(水漬/飾條,#477)可新增;感知圖見 §3.6 |

### 3.8 NB3 參考連結

- 官方發布:https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/
- Flow 整合:https://blog.google/innovation-and-ai/models-and-research/google-labs/google-flow-nano-banana-3/
- DeepMind 模型頁(未讀,網域未開):https://deepmind.google/models/nano-banana/nano-banana-3
- 社群案例庫(494 則,74 則附 prompt):https://github.com/EvoLinkAI/Awesome-Nano-Banana-3-usecases-library
  - 內附 `skills/nano-banana-live2d/references/layer-prompts.md`、`qa.md`(本節【實測】數據出處)、`skills/nano-banana-parallax/references/prompt-recipes.md`(⑤ 鎖句出處)

---

## 核心特色

- **角色一致性** — 一個 prompt 內最多 5 個角色在不同 generation 保持一致 (**儲存格敘事、storyboarding 神器**)
- **文字渲染** — Pro 版本目前業界最準：短標、長段、多語混排都能 legible
- **多圖融合 (blend)** — 合併多張參考圖
- **自然語言編輯** — 「模糊背景」「移除物件」「換姿勢」「黑白上色」…直接用中/英文指令
- **整合 Gemini 世界知識** — 不只是貼圖生成，懂「這個物件在什麼情境會是什麼樣子」
- **低延遲** — 比 Imagen 快很多，對話式編輯流暢

---

## 平台入口

| 平台 | URL | 用途 |
|---|---|---|
| **Gemini App** | `https://gemini.google.com/` | 對話中生圖/編輯 |
| **Google Search AI Mode** | 搜尋列 | 搜尋式觸發 |
| **Google Lens** | 手機 app | 圖像分析 + 衍生 |
| **Flow** | `https://labs.google/fx/tools/flow` | 切到「圖片」模式 (搭配 Veo 3.1 生影片) |
| **Google AI Studio** | `https://aistudio.google.com/` | 開發者測試 |
| **Vertex AI** | Google Cloud Console | 企業 API |
| **fal.ai / Replicate** | 第三方 | 代理 API (可能有 latency 差) |

---

## 定價 (Gemini 2.5 Flash Image，2026 起參考)

- Input + output tokens billed separately
- **每張圖 = 1,290 output tokens**
- Output pricing: **$30 / 1M tokens**
- **每張圖約 $0.039 美金** (比 Midjourney 便宜，比 Flux Schnell 貴)

Nano Banana 2 / Pro 的具體定價見 Google AI docs，隨版本調整。

---

## Prompt 公式 (官方推薦)

**結構化 brief，按重要性由高到低排序：**

```
[Subject] + [Action / relationships] + [Setting] + [Style / medium] +
[Composition / camera]
```

### 5 個核心元素

| 元素 | 說明 | 範例 |
|---|---|---|
| **Subject** | 誰/什麼，**具體** | `a stoic robot barista with glowing blue optics` |
| **Action & relationships** | 在做什麼，與誰/物件互動 | `carefully pouring espresso into a glass mug` |
| **Setting** | 地點、時間、天氣 | `in a cozy rain-streaked cafe at dusk` |
| **Style & medium** | 攝影/插畫/3D/油畫 | `studio photography, soft box lighting` |
| **Composition / camera** | 構圖、焦段、景深 | `close-up 85mm shallow DoF, eye-level` |

### Prompt 寫法要點

1. **從最重要到最不重要排序** — 前面 tokens 權重高
2. **具體 > 模糊** — "a fluffy calico cat wearing a tiny wizard hat" > "a cat"
3. **生成 vs 編輯是不同 mindset：**
   - 生成：描述所有元素
   - 編輯：只寫 **what is changing + what is staying** (以圖為底)

---

## 文字渲染 (Nano Banana 強項)

### 規則

- **要顯示的文字用引號包：** `a poster with the headline "MIDNIGHT DRIVE" in bold retro letters`
- **字體描述詞**：
  - `bold sans-serif`, `elegant serif`, `handwritten script`, `chrome 3D letters`, `neon glow tube`, `embossed metallic`, `pixelated 8-bit font`
- **位置描述**：`top center`, `bottom left`, `wrapping around a circle`, `diagonal banner`
- **多行 / 多語混排 (Pro 版強)**：Nano Banana Pro 可同時準確渲染英+中/日，短標+長段混合

### 範例

```
A vintage film poster, vertical format. Main title "LUNA VIDE" in huge
retro neon tube letters at top center, saturated magenta glow. Subtitle
"A Film by Yuki Tanaka" in small white elegant serif below. A silhouette
of a motorcycle rider against a deep purple twilight sky. Grain texture,
1980s aesthetic.
```

---

## 角色一致性 (5 人以內)

### 為什麼重要

傳統 AI 模型每次生成都是獨立 — 同一個角色在第 2 張圖就變臉。Nano Banana Pro 解了這個：**同一段對話中可保持最多 5 個角色的視覺一致性**。適用：
- 繪本敘事 (同一角色多場景)
- 社群 campaign (同一角色多姿勢)
- 分鏡故事板 (角色跨鏡頭一致)

### 實作方式

**方式 A — 純文字描述 (ad-hoc)：**

在 prompt 內為每個角色定義具體視覺錨 (髮色、眼睛、服裝、記號)，之後所有 prompt 重複這些描述：

```
PROMPT 1:
The main character Aya — a 25-year-old Japanese woman with chin-length
black hair, a small mole under her left eye, wearing a mustard yellow
trench coat over a cream blouse — stands at a Tokyo subway platform at
night, waiting.

PROMPT 2 (同一對話中):
Aya (same character as before) now sits at a small ramen shop counter,
same outfit, warm interior light, close-up shallow DoF.
```

**方式 B — 上傳參考圖 (最強)：**

在 Gemini App 或 Flow 裡上傳角色的 main portrait，然後後續 prompt 引用 "the person in the reference"。Nano Banana Pro 會在 **5 人以內** 保持一致。

### Storyboard 工作流範例

1. 先產 5 張角色定妝照 (每個角色一張 main reference)
2. 把 5 張同時 blend 進一個 prompt：「In this scene, characters A and C stand in a park while B watches from behind a tree...」
3. 系列鏡頭維持一致性

---

## 自然語言編輯 (Nano Banana 殺手級功能)

傳統圖像模型只能重生成；Nano Banana 可以 **對一張既有圖做局部/全局編輯**，指令用自然語言。

### 編輯指令範例

| 任務 | 自然語言 prompt |
|---|---|
| 換背景 | `change the background to a tropical beach at sunset, keep the subject unchanged` |
| 移除物件 | `remove the telephone pole behind the person` |
| 換姿勢 | `keep the same person and outfit, change the pose to seated with legs crossed` |
| 加物件 | `add a pair of round wire-frame glasses on her face` |
| 改天氣 | `make it raining heavily, keep everything else the same` |
| 黑白上色 | `colorize this black and white photo with natural skin tones and warm ambient light` |
| 風格轉換 | `convert to Studio Ghibli animation style, keep composition and subject identical` |
| 文字修改 | `change the text on the sign from "OPEN" to "CLOSED", same font and color` |

### 編輯 mindset

**核心：講清楚「改什麼 + 保留什麼」**

```
❌ 不明確：
"make it better"
"change the look"

✅ 明確：
"keep the subject's face, hair, and clothing unchanged. Change only the
background from a plain studio to a sunlit meadow with wildflowers."
```

---

## 多圖融合 (Blend)

餵多張參考圖，讓 Nano Banana 把元素合成進一張：

```
Reference image 1: A person's portrait.
Reference image 2: A vintage leather jacket.
Reference image 3: A rainy Tokyo street photograph.

Task: Create an image where the person from reference 1 is wearing the
jacket from reference 2, walking through the scene from reference 3.
Same lighting tone as reference 3.
```

這比 Midjourney 的 `--oref` 更靈活 — 不只是「套一個角色」，是「從多張圖取不同元素 blend」。

---

## 物件合成進場景 (game asset / 把物件放進背景圖) — 實測通用模板

**情境：** 有一張「場景/背景圖」+ 一張「物件圖（去背或純底）」，要把物件放進場景的指定位置、指定大小，並讓它**被周圍環境的光照、材質、反射影響**，自然融入。

**核心心法（2026-06 實測）：「少寫、整包交給模型對齊」勝過「逐條指定影子方向」。**
不要逐項硬寫 cast shadow 角度 / rim light 方向 / AO 強度 — 那容易跟畫面打架且很脆。改成**只下「材質與光照向周圍對齊」的整包指令**，讓 Gemini 用世界知識自己算光影反射，融入度反而更高、更通用。位置與大小用「不改變圖2原來的大小跟位置」鎖住即可。

### ✅ 勝利模板（逐字可貼，繁中原句 — 使用者實測有效）

```
請參考圖1的基本構圖（只參考構圖，依需求做調整，並重繪一張），
使用圖2作為地上置放雕像的圖案（請使用圖2的圖案）

需求：

game art background asset

將圖2置放於畫面中，不改變圖2原來的大小跟位置
調整材質符合周圍的材質表現，符合周圍的光照、反射、漫反射
```

### 通用化版本（換 [物件] / [場景類型]）

```
請參考圖1的基本構圖（只參考構圖，依需求做調整，並重繪一張），
使用圖2作為要置放的 [物件]（請使用圖2的圖案）

需求：

game art background asset

將圖2置放於畫面中，不改變圖2原來的大小跟位置
調整材質符合周圍的材質表現，符合周圍的光照、反射、漫反射
```

### 為什麼這個 prompt 好用

| 句子 | 作用 |
|---|---|
| `參考圖1的基本構圖（只參考構圖…並重繪一張）` | 准許模型**重繪整張**（連背景一起重畫），所以光影是「一次算出來的一致場景」，不是「貼上去再補影子」→ 這是融入感的關鍵 |
| `使用圖2的圖案` | image-grounded 鎖物件造型，不靠文字描述外觀（避免漂移） |
| `不改變圖2原來的大小跟位置` | 用一句話鎖住位置/比例，免去繁複的座標描述 |
| `game art background asset` | 一個詞定調用途 → 觸發遊戲美術資產的打光/質感先驗 |
| `符合周圍的光照、反射、漫反射` | **整包**交給模型對齊，比逐條指定影子方向通用、不打架 |

### 換場景 = 換圖1 就好

同一個物件 + 同一句 prompt，只要把**圖1 換成不同氛圍的場景**（晨光森林 / 霧林沼澤…），模型會自動把物件重打光成那個場景的調性（暖陽版 vs 冷霧長苔版），物件材質、苔蘚、青苔覆蓋都會跟著環境變。**做一套資產的多場景變體超快。**

### 仍想微調時（可選，逐步加，不要一次全上）
- 要更荒廢/長在森林裡：加 `物件上長出青苔、地衣與藤蔓，像在此處數百年`
- 接地還是飄：加 `底座與地面自然交界，苔蘚與落葉爬上底座邊緣`
- 太銳利像貼紙：加 `物件吃與背景相同的大氣霧氣與景深`

---

## 與競品速查

> ⚠️ 此表為 NB Pro 時期(2026 上半年)比較;2026-12 各家新版本見 [model-picker.md §版本表](model-picker.md)。

| 能力 | Nano Banana Pro | Seedream 4.5/5 | Flux 1.1 Pro | Midjourney v7 |
|---|---|---|---|---|
| 文字渲染 | ⭐⭐⭐⭐⭐ 業界第一 | ⭐⭐⭐⭐⭐ 中英文雙強 | ⭐⭐⭐⭐ | ⭐⭐⭐ |
| 角色一致性 | ⭐⭐⭐⭐⭐ (5 人) | ⭐⭐⭐ 需要 reference | ⭐⭐⭐ Kontext | ⭐⭐⭐⭐ --oref |
| 自然語言編輯 | ⭐⭐⭐⭐⭐ 對話式 | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ Kontext | ⭐⭐ |
| 寫實攝影 | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ 最寫實 | ⭐⭐⭐⭐ |
| 藝術插畫 | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ 美感最高 |
| 中文文化 | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ 中式最強 | ⭐⭐ | ⭐⭐⭐ |
| 多圖融合 | ⭐⭐⭐⭐⭐ 原生 | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ Kontext | ⭐⭐⭐ |
| 定價 | $0.039/image | 中低 | 中 | 訂閱 $10+/月 |
| 商業授權 | ✓ Google 授權 | ✓ | ✓ Pro | ✓ Basic+ |

**什麼時候選 Nano Banana：**
- 做 **海報/貼文/文字為主的設計**，要英文 legibility
- **角色一致性** 的 storyboarding 或敘事 campaign
- 要 **對話式編輯** (Gemini App 自然流)
- 要 Google 生態整合 (Flow → Veo 3.1 i2v，搭配 Gemini 上下文)

**什麼時候選別的：**
- 中文藝術 → Seedream
- 極限寫實 → Flux 1.1 Pro
- 美感藝術插畫 → Midjourney v7
- 本地/開源 → SDXL / Flux Dev / Flux Schnell

---

## 完整範例

### 1. 海報 (文字渲染強項)

```
A minimalist movie poster, vertical 2:3 aspect. Main title "NEON HARBOR"
in large chrome 3D letters at top center, subtle pink-cyan glow edge.
Subtitle "A Film by Alex Chen" in thin white serif below. A silhouette
of a ship against a magenta-to-purple gradient sky, distant city lights.
Clean composition, grain texture, late 1980s Drive aesthetic.
```

### 2. 角色一致性 (多張 storyboard)

```
Scene 1: Hana (25, short black hair, green cardigan over white blouse,
round wire glasses) reads at a window seat in a cafe, morning light.

Scene 2: Hana (same person, same outfit) looks up as a stray cat jumps
onto the windowsill outside.

Scene 3: Hana smiles and slowly opens the window, reaches out.

All three scenes in the same illustrated style, warm color palette,
Studio Ghibli inspired, consistent character appearance.
```

### 3. 編輯 (既有圖 + 指令)

```
[Input image: a photo of a man in a blue shirt standing in an office]

Prompt: Keep the man, his shirt, and his pose identical. Change only the
background to a tropical beach at golden hour, with soft bokeh palm
trees. Adjust his shirt lighting to match warm sunset tones, but don't
change the shirt color itself.
```

### 4. 多圖 blend

```
Reference 1: [A person's headshot]
Reference 2: [A vintage motorcycle]
Reference 3: [A desert highway at sunset]

Create: The person from ref 1 riding the motorcycle from ref 2 down the
highway in ref 3. Maintain the person's face exactly. Warm golden hour
lighting matching ref 3. Dynamic low-angle tracking shot composition.
```

---

## 中文支援

- **視覺理解中文場景：** 良好 (廟宇、漢服、毛筆書法、節慶元素)
- **中文字渲染：** 英文 > Nano Banana Pro > Seedream 5 (2026-04 印象，Seedream 對繁中書法偏好度仍有優勢)。Pro 版中文可用但複雜字體 (明體/隸書等) 仍偶有錯字
- **中文 prompt：** Nano Banana 原生支援中文 prompt (Gemini 本來就多語)；但習慣寫英文 prompt 的使用者可留 prompt 英文，文字內容(要顯示的字) 用中文引號包

---

## 常見錯誤

- **Prompt 太抽象** (`a cool scene`) → 輸出 generic。務必具體
- **要顯示的字不加引號** → 字變成場景元素 (變招牌圖)
- **編輯模式寫得像生成** — 忘記講「保留什麼」，結果 AI 重畫整張
- **角色一致性超過 5 人** — 模型上限，6+ 人會開始跑掉
- **塞太多元素進一張** — 5 個以上主要元素會相互干擾；盡量一圖一主題

---

## Flow 裡的 Nano Banana (2026-04 觀察)

在 [Flow](../automation/site-profiles/flow.md) 編輯器的模型選擇面板：
- 內容類型切 **「圖片」** (預設是「視頻」)
- 下拉會顯示可用的 image 模型，包含 **Nano Banana / Nano Banana Pro** 變體
- 生成完的圖可作為 Veo 3.1 的 **首幀 (I2V)** — 這是 Google 生態最強的 image-to-video 工作流

實測待補 (下次操作 Flow image mode 時更新此檔和 site-profile)。

**2026-12 更新:** Flow 已上 **Nano Banana 3** + 新影像編輯器 + 8 個 Flow Tools(拆層 / SVG 萃取 / 文字處理),見 §🆕 Nano Banana 3 §3.2。

---

## 連結

- 官方 DeepMind Prompt Guide：https://deepmind.google/models/gemini-image/prompt-guide/
- Google Cloud Ultimate Prompting Guide：https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana
- Google Developers Blog 發布公告：https://developers.googleblog.com/en/introducing-gemini-2-5-flash-image/
- Google AI 官方文檔：https://ai.google.dev/gemini-api/docs/models/gemini-2.5-flash-image
- Vertex AI 整合：https://cloud.google.com/blog/products/ai-machine-learning/gemini-2-5-flash-image-on-vertex-ai
- Nano Banana Pro (Gemini 3 Pro Image) 發布：https://blog.google/innovation-and-ai/products/nano-banana-pro/
- Nano Banana Pro Tips (Google Blog)：https://blog.google/products/gemini/prompting-tips-nano-banana-pro/
- Leonardo.Ai Prompt Guide：https://leonardo.ai/news/nano-banana-prompt-guide/
- 75 Prompts + Pro Guide (ImagineArt)：https://www.imagine.art/blogs/nano-banana-pro-prompt-guide
- Travis Nicholson Style List (Medium)：https://travisnicholson.medium.com/complete-list-of-prompts-styles-for-nano-banana-ai-images-ee2229f1c48c
- Nano Banana vs Seedream vs Flux 2 (WaveSpeedAI)：https://wavespeed.ai/blog/posts/seedream-5-0-vs-nano-banana-pro-gpt-image-flux-klein-qwen-image-comparison-2026/
