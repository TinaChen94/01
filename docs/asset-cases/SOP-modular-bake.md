# SOP — 模組化關卡打光 Bake(新關卡開工清單)

> 新關卡照這份**一步一步勾**。只寫「做什麼 / 改什麼 / 怎麼判斷過關」;
> 為什麼這樣做、踩過什麼坑,點各步驟的連結回 [C1](C1-blender-modular-bake-pipeline.md)(灰模驗接縫)/
> [C2](C2-blender-final-combined-bake.md)(正式貼圖單張 Combined Bake)。
>
> **叫用詞:**「照模組 bake SOP」「新關卡 bake」「照 C1+C2」。
> 開新對話時把 §0 填好貼給 Claude,它會告訴你哪些步驟可以跳、哪些參數要改。

**Blender 4.x / Cycles(GPU)。腳本:** C1 → [`tools/blender-modular-bake/`](../../tools/blender-modular-bake/)、
C2 → [`tools/blender-final-bake/`](../../tools/blender-final-bake/)(兩個 README 有 Blender 中文區塊名對照)。

---

## 0. 開工前:填這張表(貼給 Claude)

```
新關卡:              (例:地下墓穴 Level 2)
模組種類 / 數量:     (例:直向×3、轉角×2、十字×1、大廳×1)
最大的模組:          (例:大廳,約 60×60 m)← 決定要不要開 8192 / 拆物件
模組所在 Collection: (例:LEVEL2_HIGH)
地板:                (跟模組一起 / 獨立 tile,幾塊?)
貼圖狀態:            正式貼圖已給 / 還沒給(先灰模)
引擎限制:            一物件一張圖?能不能即時反射?貼圖尺寸上限?
遊戲鏡頭高度:        (例:1.7 m 第一人稱 / 俯視 10 m)
有沒有體積霧:        (霧 bake 不進去,引擎另加)
```

### 依答案決定走哪段

| 情況 | 走哪段 |
|---|---|
| 貼圖還沒給 / 模型新拿到、沒驗過 | **A 灰模驗接縫** → 之後再 B |
| 已有正式貼圖、模型驗過 | 直接 **B 正式 bake** |
| 引擎**可以**多張圖或有 lightmap | B 可簡化:只 bake 光影(Diffuse)當 lightmap,不必 Combined |
| 引擎**一物件一張圖、不能即時反射**(同古堡) | **B 完整流程**(Combined + 反光) |

---

## 1. 每關要改的參數(其他都不用動)

| 參數 | 在哪些腳本 | 古堡用的值 | 怎麼決定 |
|---|---|---|---|
| `COLLECTION` | 全部 | `TINA_HIGH` | 新關卡模組所在 Collection |
| `GREY` | C1 01/02/05 | `GREY_TEST` | 灰材質名稱(注意 GREY / GRAY 拼法) |
| `DENSITY` | C1 05、C2 00 | 16 px/m | 驗接縫 16 夠;要更細才往上,時間/記憶體 ×4 |
| `MAX_RES` | C2 00 | 8192 | 引擎貼圖上限;記憶體 ≤ 32 GB 用 6144 |
| `EYE_HEIGHT` | C2 01/01b/02 | 1.7 m | **遊戲鏡頭高度**;俯視遊戲要調高 |
| `VERSION` | C2 01/01b | 3 | 新關卡從 1 開始;每次全部重 bake +1 |
| `SAMPLES` | C2 01/01b | 256 | 有雜點 → 512 |

> 新關卡建議**另存新 .blend**,`bake_final/` 跟著放旁邊;換電腦要一起帶走。

---

## A. 灰模驗接縫(C1)— 貼圖還沒來時

目的:先確認**模型接口**和**燈光擺法**沒問題,貼圖來了就不用再懷疑這兩件事。

- [ ] **A0 另存測試檔**(合併、刪材質不可逆)
- [ ] **A1 拼地圖**:模組按實際接法拼好,每個接口都有鄰居(不要單一模組空場景 bake)→ [C1 §0](C1-blender-modular-bake-pipeline.md)
- [ ] **A2 關外部光**:World Strength = 0;切 **Rendered** 確認全黑 → [C1 §2.1](C1-blender-modular-bake-pipeline.md)
- [ ] **A3 灰材質**:建 `GREY_TEST`(Hex `767676`、Roughness 0.5)
- [ ] **A4 合併**:Alt+H 顯示全部 → 選模組 Root Empty → `01_join_clean.py`(順便換灰)
- [ ] **A5 BakeUV**:`03_bake_uv.py`
- [ ] **A6 反面**:Overlays → Face Orientation 巡一遍;有紅面 → Walk 站到紅色前跑 `04_fix_normals.py`
- [ ] **A7 解析度 + bake 目標**:`05_bake_targets.py` → Console 表 **px/m 各模組差 2 倍以內**;撞上限就整體調低 DENSITY
- [ ] **A8 打燈**:燈做成模組附屬(同類燈 Ctrl+L → Link Object Data,一盞改全部改)
- [ ] **A9 試 bake 一個小模組**:`06_prepare_bake.py` → 只選一個 → Render 設定(下表)→ Bake → 看圖
- [ ] **A10 全部 bake**:`06` → Bake(約 2048 模組 40 秒/個)→ `07_save_and_preview.py`
- [ ] **A11 巡接縫**:Material Preview + Walk,逐一看接口(判讀表見 [C1 §3 巡接縫判讀](C1-blender-modular-bake-pipeline.md))

**A9 的 Render 設定**:Render Max Samples **256**(不是 Viewport 那組)/ Bake Type **Diffuse** /
Direct ✅ Indirect ✅ **Color ❌** / Target Image Textures / Margin 16 px。

**過關條件**:灰模接口沒有亮線、暗線、整片亮度跳變。有問題先修**模型**(頂點、法線)或**燈**,不要等貼圖。

---

## B. 正式 bake(C2)— 拿到正式貼圖後

- [ ] **B0 另存副本**,確認標題列是新檔名(腳本會自動 Ctrl+S)→ [C2 §1.2](C2-blender-final-combined-bake.md)
- [ ] **B1 檢查同事的 UV**:有第二套 UV 的話 → Select Overlap;**有重疊或超出方格 → 不能用**,讓腳本新增 BakeUV → [C2 §1.3](C2-blender-final-combined-bake.md)
- [ ] **B2 Face Orientation** 再看一次(同事版本可能又有反面)
- [ ] **B3 地板決定**:bake 牆面時地板掛什麼材質(正式 / GREY_TEST / 平均色)→ 見下方 §B 地板規則
- [ ] **B4 檢查腳本**:`00_check_uv_res.py` 重複 Alt+P 到「全部完成!」→ 看表
  - px/m 各模組差 **1.3 倍以內**為佳;「已達上限」→ 調 `MAX_RES` 重跑(只重算解析度,幾秒)
  - 當掉:重開再跑,會自動降級排法
- [ ] **B5 試算小模組**:`02_bake_quick_targets.py`(`TARGETS` 填一個小模組、`QUICK=True`)→
  `03_toggle_view.py` 在 **Rendered** 下 TOGGLE 對照 → 不像就調燈/參數再試
- [ ] **B6 試算最大模組**一次(2048 / 64 samples)
- [ ] **B7 正式全部**:`01_bake_final_all.py` 一直 Alt+P 到「全部完成!」
- [ ] **B8 個別重算**(有需要):`01b_bake_final_targets.py`(TARGETS 或選取;自動備份 `_old.exr`)
- [ ] **B9 驗收**:`03_toggle_view.py` 逐一對照(判讀表見 [C2 §4](C2-blender-final-combined-bake.md))
- [ ] **B10 收尾**:`03` 設 `MODE="RESTORE"`、`ONLY_SELECTED=False` 跑一次 → 存檔 / 匯出 → 交 `bake_final/FINAL_*.exr`

### 時間參考(古堡實測,GPU)

| 解析度 | 試算(≤2048 / 64) | 正式(256 samples) |
|---|---|---|
| 2048 | < 1 分 | 1~2 分 |
| ~3000 | — | 2~4 分 |
| ~5000 | — | 5~8 分 |
| 8192 | 2~4 分 | 15 分以上 |

### 地板規則(→ [C2 §4.5](C2-blender-final-combined-bake.md))

- 地板材質會透過**反彈光**與**反光**影響牆腳、柱底(最大)、天花板(較小)。
- 正式地板跟 #767676 亮度差不多 / 只是驗接縫 → GREY_TEST 可以。
- 正式地板明顯偏暗、偏色,或是最終交付 → 掛正式地板,或把 GREY 調成**正式地板平均色**(PS:濾鏡 → 模糊 → 平均)。
- 地板一定要**顯示**;地板 bake 時牆面要掛正式材質(不能停在預覽材質)。
- 地板材質事後換了 → 先試算一個貼地面積大的模組比較,差很多就 `VERSION + 1` 全部重 bake。

---

## 卡住時查這裡

| 症狀 | 先看 |
|---|---|
| 整片死黑、骨架有光 | 反面 → A6 / [C1 §3 步驟 4](C1-blender-modular-bake-pipeline.md) |
| 洋紅色 | 找不到圖 → C1 `08_relink.py`;換電腦要帶 `bake_final/` |
| 雜點 | Render(不是 Viewport)的 Max Samples 調高 |
| Bake 按鈕灰色 | 沒選物件 / 在 Edit Mode / 選到 Empty |
| 一邊清楚一邊糊 | px/m 不一致 → A7 / B4 |
| Combined 整片發白 | Glossy + View From Above Surface → 要用 Active Camera(C2 腳本已設) |
| Combined 太黑 | Glossy 被關掉 |
| 刪了 EXR 沒重算 | 01 看物件上的 `final_ver` → 用 01b 指定重算 |
| Blender 沒回應 | 看 Console 有沒有新行、工作管理員 CPU;**別點 Console 黑視窗**(按 Esc 解除) |
| 霧不見了 | 體積霧 bake 不進去,引擎另外加 |

---

## 交付前最後檢查

- [ ] `03` RESTORE 過,模型身上沒有 FINALVIEW_ / VIEW_ 預覽材質
- [ ] `bake_final/` 每個模組都有 `FINAL_<模組>.exr`(`_old.exr` 是備份,不用交)
- [ ] 跟引擎確認色彩:EXR 是線性值,Blender 的 Exposure / View Transform 沒 bake 進去 → 進引擎要另外對色
- [ ] 這關的參數(§1 表)和踩到的新坑,記進新案例(C3、C4…)

---

## 已知還沒解決(做到時跟 Claude 說)

- EXR → 引擎格式(PNG 等)的輸出腳本
- 地板分層烘焙 + PS 合成(C3 整理中)
- C1 灰模 bake 仍是手動按鈕(可改成 C2 那種一次一個、可續跑)
