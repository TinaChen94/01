# 專案說明

遊戲美術資產的 AI 生成實驗 repo:灰盒(greybox)→ game art background、
資產拆解/去背、4K 放大與細節增強管線。

## 實戰紀錄(重要 — 先讀索引)

所有驗證過的管線、逐字 prompt、鎖句字典、踩坑教訓都記錄在:

- **索引:** [docs/asset-cases/README.md](docs/asset-cases/README.md)(最上方「口令對照」:「拆掉這張概念圖」「我要自己建模加貼圖」與「照 B15 / 照 A13」等案例編號的差別)
- **A1** — 哥德陵墓:概念圖拆資產/去背/正交參考板
- **B1** — 夜霧森林背景:4K 放大 + 地面材質細節管線(Leonardo Universal
  Upscaler 2× + Nano Banana 2 材質保真 pass;含鎖句字典與平台設定表)

使用者說「B1」「照 B1 配方」「鎖句字典」等,即指這些紀錄 — 先讀對應檔案再回答。

## 命名慣例

- `A*` = 資產拆解/去背案例;`B*` = 背景/模組生成管線案例;`C*` = 自動化 / DCC 腳本管線案例(附 `tools/` 腳本);`D*` = 新模型 / 平台實測案例
- 新案例:在 `docs/asset-cases/` 加 `<編號>-<slug>.md` 並更新索引表
- 案例圖檔放 `docs/asset-cases/images/`,檔名前綴對應編號(如 `b1-*.png`)

- **A12** — 哥德雙開門紅色加強:HSV 顏色門檻自動遮罩(碎片化單色區不用手選)
  + PS 調整圖層收尾;腳本 `tools/color-range-mask/color_mask.py`
- **A13** — 陷阱道具拆解(電鋸 + 尖刺)。⭐ 核心:**2D 正交正面圖 + 3D 模型 OBJ/UV → 程式烘貼圖**
  (使用者說「烘貼圖」「照 A13 烘」「正面圖烘進 UV」即指此;
  為 concept→3D「拆掉這張概念圖 / 三視圖重建」的延伸:概念圖 → 正面正交圖 → 3D+UV → 貼圖產生);其他:AI 出材質/程式修幾何(齒數等距、正圓、
  鏡射、tile 變化型、正八邊導引)、從 OBJ 算正交底稿 → 烘進模型 UV(防拉扯)、古銅轉銀、
  Unity EnvCube;腳本 `tools/trap-texture-tools/`;**本機網頁工具(不需 Claude)**:
  `tools/trap-texture-tools/bake-tool.html`(烘貼圖)、`tools/envcube-tool/envcube-tool.html`
  (使用者說「EnvCube」「環境貼圖」「金屬反射」即指此;丟一張場景截圖即可)
- **B2** — 灰盒 → 夜森林地面模組(master tile):貼材質灰盒管線
  (貼圖烙分佈 → NB2 圖案活化 → 頂光 polish → PS 收邊);
  三路線成敗對照(NB2 幾何滲漏 / SD 畫布填滿症 / 貼材質正解)
- **B4** — master 貼圖 → 套圖變體道路縫合(同圖材質替換):區域編輯鏈、
  套圖三規則、直路兩路線攻防、端頭版、零變化除錯、四方連續 SOP
- **B5** — master 主題翻譯:森林→雪地三檔位(薄雪/厚雪/冰殼):
  鎖分層(大形鎖/小形授權)、鏈要短(調色歸 PS 預設)、色票板配比
- **B6** — 三相機管線(遊戲/出圖/生成相機解耦、反解相機 homography、
  品質三資源);B7 的上游、B4/B5 的產出源
- **B8** — 場景就地生成障礙物(石堆/倒木堆):紅圈定位法(placement map)、
  OBJECT-PLACEMENT 定性句、整包光影對齊、**尺寸錨定法**(治「大一點」尺寸震盪)
- **B10** — 萬聖夜魔森背景:風格 DNA 五層拆解 + 母題清單 + 風格鎖句 +
  引擎場景重打光實測(✅ 路線 A 一次過)
- **B11** — 月夜 RPG 森林背景:明亮 mid-key 風格 DNA + 葉團渲染理想 +
  體積兩 pass(樹幹細節/葉團分開跑)+ PS 合成回引擎資產卡
- **B12** — 跨圖天空移植(只搬一層):BASE/SKY DONOR 標籤 + 地平線鐵幕 +
  樹冠縫隙透空鎖 + 重調色進 BASE 色盤;附天空 UE5 質感 pass、紅圈畫記編輯搬光源
  (原開發分支編 B8,合併時 B8~B11 已被佔用故改號 B12)
- **B15** — 熔岩要塞:灰盒 → 正面牆 + 直向走道 + 柱子設定稿(8 格板 de-lit + 寶石);
  色框定位圖、先拼貼再融合、**灰盒幾何贏過參考設定稿 / AI 不會轉設定稿**(NB/GPT 皆然)、
  Crop-Gen-Paste、火盆形狀鎖、比例錨定;第二階段:配色規則、遮罩守範圍、破壞版示意稿、
  **灰模當底圖(IMAGE 1)**、只給一張圖調色(對話中稱 B14,因 B14 已被他分支佔用改 B15)。
  使用者說「照 B15」「熔岩要塞」「灰模當底圖 / 灰模上材質」「破壞版示意稿」「加鐵鍊固定環」
  「遮罩守範圍」「冷暖對比 / 熔岩溫度」「柱子 de-lit / 8 格板」即指此 — 先讀檔再動手;
  B15 的通則已收進 `ai-media-generator` 的 concept→3D(說「拆掉這張概念圖」也會用到)
- **B16** — 哥德地城資產組(柱子→窗戶,**B15 下游**):柱子 3/4 三視圖重建
  (雙圖設計/相機解耦;prompt 定版取自 B15 §5.2;**厚度 AI 控不穩、紅框也不穩 → 最終 PS**)
  + 場景摳圖(保光影軌/逐項點名刪/紅框)+ 去光鎖「柱子母色票」`#4D443A`(骷髏/龕/窗框)。
  **去光最大坑:寫 `flat/even/uniform` + creativity 高 → NB 重畫成扁平向量、紋理全失;
  解法 = 保 texture/relief + 給有範圍的 HEX 色票 + 明令禁扁平 + creativity 壓 0.2**。
  使用者說「照 B16」「柱子三視圖 / 3/4 重建」「摳圖去光鎖色」即指此 — 先讀檔再動手。
- **C1** — 模組化走廊灰模 Bake → 驗接縫(Blender 4.5 Cycles):拼好整場再 bake、
  中性灰 #767676、`_J` 合併 + BakeUV、法線反面雙階段修復、16 px/m 動態解析度、
  Diffuse(Color 關)純光影 → EXR + 自發光巡接縫;腳本 `tools/blender-modular-bake/`
  (第一段)。使用者說「照 C1」「照 C1+C2」「灰模 bake 驗接縫」即指此 — 先讀檔再動手
- **C2** — 正式貼圖 → 單張 Combined Bake(古堡打光二版):共用材質暫插 bake 節點、
  Concave 重排 + 實際 UV 面積算解析度(上限 8192)、分批自動降級、Combined + 暫時相機
  (模組中央眼高,Active Camera)治反光發白;腳本 `tools/blender-final-bake/`(地板分層 C3 待補)。
  使用者說「照 C2」「照 C1+C2」「Combined bake」「正式 bake」即指此 — 先讀檔再動手
- **D1** — Nano Banana 3 不同平台測試(哥德牆面拆層):Leonardo(NB2 不能拆)/ Flow 聊天代理 /
  Flow Image Extract(✂ 拆、⅄ 合、只開一層 Export flattened PNG)/ ⭐ **Gemini 網頁版**(gemini.google.com,拆資產首選);
  Gemini 四輪迭代 → T4 定版指令 + 換圖模板。**教訓:結構靠逐項點名;顏色寫「跟原圖一樣、不要變得更 X」,
  寫「保留 X 色調」會被放大**。使用者說「照 D1」「D1 拆層」「Gemini 拆層」「NB3 拆層模板」即指此 — 先讀檔再動手
- **SOP 打光公式** — `docs/asset-cases/SOP-style-relight.md`:
  Phase 1 風格建檔(一次)→ Phase 2 場景重打光(重複)。
  使用者說「照打光公式」「打光公式」「風格建檔」即指此 SOP — 先讀檔再動手。
- **SOP AI PBR** — `docs/asset-cases/SOP-ai-delight-pbr.md`:
  帶光材質/場景圖 → 去光 → PBR 整套貼圖 → Blender 重打光。
  含去光模板(列點刪)、各 map 模板(對齊鎖/擋 albedo 汙染)、
  **normal 一律從 height 派生**(生成式三連敗實證)、Blender 踩坑
  (Metallic=1 變金屬 / AO 雙乘變黑 / AgX / 綠通道)、三 worked example
  (牆/拱頂/地板)與程序工具 `tools/pbr-derive/`。
  使用者說「delight pbr」「delight」「AI PBR」「去光出 PBR」「照 AI PBR 配方」
  即指此 SOP(= 2 步驟:1 去打光 → 2 出 PBR 整套貼圖)— 先讀檔再動手。

- **SOP 模組 bake** — `docs/asset-cases/SOP-modular-bake.md`:新關卡打光 bake 開工清單
  (§0 開工表 → 參數表 → A 灰模驗接縫 / B 正式 Combined bake 勾選步驟 → 地板規則 → 卡住查表)。
  使用者說「照模組 bake SOP」「新關卡 bake」「新關卡打光」即指此 — 先讀檔,再依 §0 開工表逐步引導。

## 進行中

- **B13 — 寫實貼圖 → 手繪風格化(style transfer):✅ 定版 + 七張套圖量產**
  (Ruined King 級厚塗;v3 定調 + v4.2 量產兩段式,master 色票板庫)。
  完整配方/七次踩坑/成品圖在
  `docs/asset-cases/B13-handpainted-style-transfer.md`(此分支新增;
  main 已有他人的 B8,故編為 B13);待辦:Match Color、驗縫、引擎 3×3 驗收。
- **B7 — 三相機 → Unreal 重現:✅ 三相機全數通過**(UE 5.5,數值直搬
  零誤差)。腳本與鎖檔 json ×3 在 `tools/unreal-camera-port/`,
  定案值/SOP/踩坑在 `docs/asset-cases/B7-unreal-camera-port.md` —
  日後在任何 UE 專案重現,跑 import 腳本指向 locked/ 的 json 即可。
- **B2 待辦:** 引擎投影最終驗收 → 通過後量產橫/直/十字/T 套圖
  (同配方同 prompt 三連);B1 穩定度矩陣「模組成品」格同時補上。
  關鍵教訓已收進 B2:幾何滲漏、像素預算(Crop-Gen-Paste)、
  頂光 = 立體感+可旋轉兩全、AI 畫的深度圖不可信。

## concept→3D 互動方式(使用者指定)

使用者說「拆掉這張概念圖」「concept→3D」「三視圖重建」「我要自己建模加貼圖」時:**一步一步引導詢問,不要一次跑一大串**。
每輪只做目前這一步、先問 1~2 個決策問題、收到結果檢查後才進下一步,回覆結尾寫「下一步:…」。
說了「我要自己建模加貼圖」= 用途已定,免問、直接走完整鏈(概念圖 → 正面正交圖 → 3D+UV → 烘貼圖);否則第一步先問用途:**2D 素材 / image-to-3D 做到正交圖就收;只有「自己建模 + 貼圖」才走到 3D+UV → 烘貼圖**。
階段表見 `.claude/skills/ai-media-generator/SKILL.md`〈concept→3D 互動規則〉。

## 平台操作要點(Leonardo.ai)

- 輸入圖一律滿版無 letterbox;輸出 Dimensions 比例 = 輸入圖比例
- Prompt Enhance 選 None、Style 選 None(避免改寫鎖句/疊色調)
- 細節 pass 用 Nano Banana 2;保真放大用 Universal Upscaler 2× 最低 creativity

## 回覆格式:每日日期分隔線

- 每天的第一則回覆,最上方加上日期分隔線,格式為 YYYYMMDD:

  ━━━━━━ 20261020 ━━━━━━

- 同一天之後的回覆不要重複加;隔天繼續同一個工作階段時,第一則回覆換上新日期。
- 日期以台北時間(Asia/Taipei, UTC+8)為準;不確定今天日期時,先執行
  `TZ=Asia/Taipei date +%Y%m%d` 確認,不要用猜的。
- 目的:日後回頭翻查對話時,可以依日期找到當天的討論內容。
