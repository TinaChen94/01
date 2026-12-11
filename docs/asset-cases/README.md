# 資產案例實戰紀錄索引

遊戲美術資產的實戰案例總索引,三大類:

- **A 群 — 資產拆解 / 去背**:概念圖 → 去背 / 補圖 / 多視圖重建 / 局部調色(對應 `/asset-cutout` + `ai-media-generator` 的 concept→3D pipeline)。
- **B 群 — 背景 / 模組 / 管線**:灰盒 → game art 背景、4K 放大與材質細節、master 套圖變體 / 主題翻譯、三相機 → 引擎移植、風格 DNA、跨圖天空移植…。
- **C 群 — 自動化 / DCC 腳本管線**:Blender(及其他 DCC)批次腳本把重複操作流水線化,每案附 `tools/` 腳本。
- **D 群 — 新模型 / 平台實測**:新模型上線時,同一張圖跨平台跑同一任務,記錄能力差異與定版指令(結論同步進 skill)。

> 📊 **本頁只管「去哪讀哪個案例」。** 要看**數字 / 進度 / 改幾次 / 查重 / 清分支**,見 [`../STATS.md`](../STATS.md) 產出統計總表。

## 🗣️ 口令對照:該說哪句話(先看這裡)

| | 你說 | 它是什麼 | Claude 會做什麼 |
|---|---|---|---|
| **A** | 「拆掉這張概念圖」「concept→3D」「三視圖重建」 | **啟動流程**(`ai-media-generator` skill 口令) | 一步一步引導拆物件;**第一步先問最後用途**,再決定走多長 |
| **B** | 「拆掉這張概念圖」+「**我要自己建模加貼圖**」 | **同一套流程,用途已講好** | 免問用途,直接走**完整鏈**到烘好貼圖(A13 驗證) |
| **C** | 「**照 B15**」「照 A13」「B1」「**照 C1+C2**」「**照模組 bake SOP**」…(案例編號 / SOP) | **一份案例紀錄** | 打開那份紀錄,照裡面的做法與逐字 prompt 接續該專案 |

**A / B 的流程(每步只做一件事,等你傳結果才進下一步):**

```
0 確認目標 → 1 抽件 → 2 造型定稿 → 3 正面正交圖 → 4 建模+UV → 5 正交底稿上色 → 6 烘貼圖
```

| 用途(A 會在階段 0 問) | 走到 | 最後拿到 |
|---|---|---|
| 2D 素材 | 階段 0~3 | 去背正面圖 |
| 丟 image-to-3D 工具 | 階段 0~3(de-lit 軌) | 乾淨參考圖 |
| 自己建模 + 貼圖(= 說 B) | 階段 0~6 | 照你模型 UV 烘好的貼圖 |

**關聯:** A13 的經驗是流程的階段 4~6;B15 的經驗(灰模當底圖、範圍交給遮罩、AI 不會轉設定稿、只給一張圖調色)已寫進流程規則,說 A / B 也會自動套用。

**怎麼選:** 拿到**新概念圖**要拆物件 → 說 **A**(確定自己建模 → 說 **B**);要**接續某個專案**或用某案例的特定做法(如「照 B15 做破壞版」)→ 說 **C**。
各案例的情境句見該案例頁尾「日後怎麼再用」(例:[B15](B15-lava-fortress-wall-corridor-pillars.md)、[A13](A13-trap-props-saw-spike.md))。

## A 群 — 資產拆解 / 去背

| 資產 | 紀錄 | 內容 |
|---|---|---|
| **A1 哥德陵墓 Mausoleum** | [A1-mausoleum.md](A1-mausoleum.md) | ✅ 逐字 prompt + 成品圖 + 可複用結論 |
| **A2 中式石窟佛教浮雕牆** | [A2-buddhist-relief-wall.md](A2-buddhist-relief-wall.md) | ✅ concept→3D:2 視圖 + height pass(場景模組件) |
| **A3 夜森林枯樹拆件 — 去背 + 補圖(洋紅底)** | [A3-forest-tree-cutout-inpaint.md](A3-forest-tree-cutout-inpaint.md) | ✅ 模式 1.1 六件拆件 + 洋紅工作底 + 逐字 prompt ×7(實跑原文)+ 踩坑 ×8(緊裁換主角/殘留分流/浮水印) |
| **A4 古堡哥德大廳 — 概念圖拆解(建築四件)** | [A4-castle-concept-decomposition.md](A4-castle-concept-decomposition.md) | ✅ 保光影軌:紅框定位/只還原框內/反裁切/HEX鎖色/鎖結構換色調/天井廢墟救援鏈/地面B1 pass;逐字 prompt 全收。姊妹篇 A5 |
| **A5 古堡哥德大廳 — 三視圖重建(道具)** | [A5-castle-turnaround-image-to-3d.md](A5-castle-turnaround-image-to-3d.md) | ✅ 雙軌(保光影→de-lit):石像鬼(27圖)+ 火把(19圖)逐字 prompt 全收 + 正交鎖 / 固定世界光 / 鏡射左視;吊燈留過程註明不補。姊妹篇 A4 |
| **A10+A11 墓園地面材質(苔蘚草地/石板路)** | [A10-A11-ground-tiles.md](A10-A11-ground-tiles.md) | ✅ top-down 平拍 → PBR 材質(可平鋪模組,不生 mesh) |
| **A12 哥德雙開門 — 顏色範圍自動遮罩(紅色加強)** | [A12-door-color-range-mask.md](A12-door-color-range-mask.md) | ✅ HSV 門檻逐像素抓遮罩(非 AI)+ 只在遮罩內加強 + PS 調整圖層收尾;腳本 `tools/color-range-mask/`;附雙開門切分防穿模 |
| **A13 陷阱道具拆解 — 電鋸陷阱 + 尖刺陷阱** | [A13-trap-props-saw-spike.md](A13-trap-props-saw-spike.md) | ✅ 進 Unity:⭐ **2D 正交正面圖 + 3D 模型/UV → 程式烘貼圖**(UV 不用改);AI 出材質/程式修幾何(24 齒等距、正圓、鏡射、tile 變化型、正八邊導引)+ 從 OBJ 算正交底稿 → 烘進扇形 UV(防拉扯/逐節對位)+ 古銅轉銀 + EnvCube 設定;工具 `tools/trap-texture-tools/`(含本機烘貼圖網頁 `bake-tool.html`)+ `tools/envcube-tool/`(丟截圖產 EnvCube + Unity 自動匯入);踩坑 ×18 |

## B 群 — 背景 / 模組 / 管線

| 資產 | 紀錄 | 內容 |
|---|---|---|
| **B1 夜霧森林地面背景(4K 放大 + 材質細節)** | [B1-forest-bg-4k-detail.md](B1-forest-bg-4k-detail.md) | ✅ 定案管線 + 逐字 prompt + 鎖句字典 + 踩坑紀錄 + 驗收 checklist |
| **B2 灰盒 → 夜森林地面模組(master tile)** | [B2-greybox-module-pipeline.md](B2-greybox-module-pipeline.md) | ✅ 貼材質灰盒管線 + 三路線成敗對照 + 逐字 prompt 三連 + 技法字典 |
| **B3 手繪筆觸概念圖 NB2 失敗實證** | [B3-fenske-painterly-4k.md](B3-fenske-painterly-4k.md) | ❌「不能強求」範例:筆觸+角色型硬跑 NB2 材質保真 pass = 重繪級漂移(簽名搬家鐵證);此型一律走純保真放大分支 |
| **B4 master 貼圖 → 套圖變體道路縫合(同圖材質替換)** | [B4-master-variant-tileset.md](B4-master-variant-tileset.md) | ✅ 區域編輯鏈 + 套圖三規則 + 直路兩路線攻防(遮罩重畫失敗/佔位縫合正解)+ 端頭版 road_fade + 零變化除錯階梯 + 四方連續 SOP + 逐字勝利/失敗 prompt |
| **B5 master 主題翻譯:森林 → 雪地三檔位** | [B5-theme-translation-snow.md](B5-theme-translation-snow.md) | ✅ 主題翻譯/厚度/品種三層 pass + 鎖分層(大形鎖/小形授權)+ 鏈要短(調色歸 PS 預設)+ 色票板配比 + 踩坑 ×4 |
| **B6 三相機管線(遊戲/出圖/生成)** | [B6-three-camera-pipeline.md](B6-three-camera-pipeline.md) | ✅ 相機解耦架構 + 反解相機(homography)+ 品質三資源 + 踩坑 ×8;B7 的上游、B4/B5 的產出源 |
| **B7 三相機 → Unreal 重現** | [B7-unreal-camera-port.md](B7-unreal-camera-port.md) | ✅ 三相機全數通過(UE 5.5,HFOV 91.49°/116.81°/80.93° 零誤差,CAM_GEN2 pitch = 反解俯角原數字):腳本 + 鎖檔 json ×3 + 圖解 SOP + 實戰踩坑 |
| **B8 場景就地生成障礙物(石堆/倒木堆)** | [B8-scene-obstacle-placement.md](B8-scene-obstacle-placement.md) | ✅ 紅圈定位法(placement map)+ OBJECT-PLACEMENT 定性句 + 整包光影對齊;含**尺寸錨定法**(治「大一點」震盪)與尺寸迭代實錄 |
| **B9 樹資產重上色(材質特寫參考)** | [B9-tree-trunk-restyle.md](B9-tree-trunk-restyle.md) | ✅ 幾何滲漏根治法:風格參考圖裁成**無幾何材質特寫** + 極短中文 prompt(`不要改變構圖`);含 prompt 鎖形狀二連敗解剖 + 像素鎖備案(Crop-Gen-Paste + 遮罩) |
| **B10 萬聖夜魔森背景(風格 DNA + 衍生圖鎖句)** | [B10-haunted-forest-style-dna.md](B10-haunted-forest-style-dna.md) | ✅ 五層風格拆解 + 母題清單 + 逐字風格鎖句 + 平台路線 + 引擎場景重打光實測(✅ 路線 A);暗黑 low-key horror 風 |
| **B11 月夜 RPG 森林背景(風格 DNA + 衍生圖鎖句)** | [B11-moonlit-jrpg-forest-style-dna.md](B11-moonlit-jrpg-forest-style-dna.md) | ✅ 五層風格拆解 + 母題清單 + 逐字風格鎖句 + 平台路線;明亮夢幻 mid-key JRPG 風(與 B10 反向:暗部深藍通透不塗黑) |
| **B12 跨圖天空移植(圖1 天空換成圖2 天空)** | [B12-sky-transplant.md](B12-sky-transplant.md) | ✅ NB2 雙參考只搬一層:BASE/SKY DONOR 標籤 + 地平線鐵幕 + 樹冠縫隙透空鎖 + 重調色進 BASE 色盤;含天空 UE5 質感 pass(定性句平移)與紅圈畫記編輯搬光源(原開發分支編 B8,合併時改號) |
| **B13 寫實貼圖 → 手繪風格化(style transfer)** | [B13-handpainted-style-transfer.md](B13-handpainted-style-transfer.md) | ✅ 定版 + 七張套圖量產 — v3 定調/v4.2 量產兩段式 + master 色票板庫 + 逐字 prompt + 七次踩坑全歷程(生產區/查詢區雙結構;含成品圖) |
| **B15 熔岩要塞:正面牆 + 直向走道 + 柱子設定稿** | [B15-lava-fortress-wall-corridor-pillars.md](B15-lava-fortress-wall-corridor-pillars.md) | ✅ 灰盒→熔岩主題翻譯(色框定位圖/柱子壓暗+落影)+ 柱子拆解定稿(正面抽取/白模比例/石托)+ 先拼貼再融合 + 走道 5 圖 prompt + **灰盒幾何贏過設定稿(NB/GPT 實證)** + 正面→3/4(2 倍深)+ 8 格板 de-lit(火盆形狀鎖)+ 寶石比例錨定;逐字 prompt ×15、踩坑 ×34;**第二階段**:冷暖+熔岩溫度配色、惡魔彩窗(遮罩守範圍)、破壞版示意稿、直向模組轉換、雕像換臉、壁龕雕飾、灰模當底圖重做柱子三款(對話中稱 B14,因撞號改 B15) |
| **B16 哥德地城資產組(柱子→窗戶):三視圖重建 + 摳圖 + 去光鎖色** | [B16-pillar-turnaround-image-to-3d.md](B16-pillar-turnaround-image-to-3d.md) | 🟡 **[B15](B15-lava-fortress-wall-corridor-pillars.md) 下游**。一條龍:A 柱子 3/4 三視圖重建(雙圖設計/相機解耦+三鎖,prompt 定版取自 B15 §5.2)· B 場景摳圖(保光影軌+逐項點名刪+紅框)· C 去光鎖「柱子母色票」`#4D443A`(骷髏/龕/窗框)。**最大教訓:去光扁平化(68 慘敗→69 修)= 保紋理+有範圍色票+禁扁平+creativity 0.2**;含逐字 prompt + 實測數值 + 24 圖 |

> 之後每拆一個資產(鐵欄杆、墓碑、枯樹…),就在對應群組的表加一列、連到對應的 `*.md`。

## C 群 — 自動化 / DCC 腳本管線

| 資產 | 紀錄 | 內容 |
|---|---|---|
| **C1 模組化走廊灰模 Bake → 驗接縫(Blender pipeline)** | [C1-blender-modular-bake-pipeline.md](C1-blender-modular-bake-pipeline.md) | ✅ 第一段:拼好整場 → 中性灰 #767676 → 合併 `_J` + BakeUV → 法線反面雙階段修復 → 固定 16 px/m 動態解析度 → Diffuse 純光影 bake → EXR + 自發光巡接縫;腳本 ×8 `tools/blender-modular-bake/` + 踩坑 ×11 + Gemini 勘誤(續篇:COMBINED / 地板分層待補) |
| **C2 正式貼圖 → 單張 Combined Bake(古堡打光二版)** | [C2-blender-final-combined-bake.md](C2-blender-final-combined-bake.md) | ✅ 共用材質暫插 bake 節點 + 物件層預覽不動原材質;UV 用量 3%→Concave 重排、依實際 UV 面積算解析度(上限 8192,清晰度差 5 倍→1.15 倍);分批+當掉自動降級;Combined + 暫時相機(模組中央 1.7 m,Active Camera)解決反光發白/太黑;試算→正式、版本號續跑、TOGGLE 對照;腳本 ×6 `tools/blender-final-bake/` + 踩坑 ×12 + Gemini 勘誤 |

## D 群 — 新模型 / 平台實測

| 資產 | 紀錄 | 內容 |
|---|---|---|
| **D1 Nano Banana 3 不同平台測試:哥德牆面拆層** | [D1-nb3-platform-layer-split.md](D1-nb3-platform-layer-split.md) | ✅ Leonardo(NB2,不能拆)/ Flow 聊天代理 / Flow Image Extract(✂ 拆 ⅄ 合、Export flattened PNG)/ ⭐ Gemini 網頁版 四路線對照;Gemini 四輪指令迭代 → **T4 定版**(逐項點名 + 「跟原圖一樣、不要變得更 X」;強調特徵會被放大)+ 換圖模板 + 驗收 checklist;35 圖(四平台截圖 + Gemini 四輪全部單層與疊合) |

## 固定公式(SOP)

| 公式 | 檔案 | 內容 |
|---|---|---|
| **風格母本重打光(兩段式)** | [SOP-style-relight.md](SOP-style-relight.md) | Phase 1 風格建檔(一次)→ Phase 2 場景重打光(重複):前處理 + 佔位符 prompt 模板 + 驗收 + 失敗分流;叫用詞「照打光公式」 |
| **AI 去光 → PBR 整套貼圖** | [SOP-ai-delight-pbr.md](SOP-ai-delight-pbr.md) | 帶光材質/場景圖 → 不受光 PBR 整套(base/height/normal/roughness/metallic/AO)→ Blender 重打光:分型(場景板/tileable)+ 去光模板(列點刪)+ 各 map 模板(對齊鎖/擋 albedo 汙染)+ **normal 一律從 height 派生(生成三連敗實證)** + Blender 踩坑(Metallic=1/AO 雙乘/AgX/綠通道)+ 三 worked example(牆/拱頂/地板,含 Leonardo 連結)+ 程序工具;叫用詞「AI PBR」「照 AI PBR 配方」 |
| **模組化關卡打光 Bake(新關卡開工清單)** | [SOP-modular-bake.md](SOP-modular-bake.md) | §0 開工表(貼給 Claude)→ 每關要改的參數表 → A 灰模驗接縫(C1)/ B 正式 Combined bake(C2)勾選步驟 + 時間參考 + 地板規則 + 卡住查表 + 交付前檢查;叫用詞「照模組 bake SOP」「新關卡 bake」 |

## 預覽 — A1 陵墓正視參考板

![A1 mausoleum front orthographic](images/mausoleum-front-ortho.png)
