# 實戰紀錄 — B16 柱子三視圖重建:FRONT plate → 3/4 深度視圖(concept→3D turnaround)

> 把一張【正視 FRONT plate】的石柱 / 火把柱,重建成帶正確厚度的【3/4 視角】,
> 供 image-to-3D / 高模重建參考。
> 對應工作流:`ai-media-generator`(concept→3D / 三視圖重建);**承 B15 對話串**(火把柱 / 石柱模組)。
> 平台:Nano Banana(edit / I2I)/ Leonardo Image2Image(Creativity 低、Enhance·Style = None)。
> 前置:[A5](A5-castle-turnaround-image-to-3d.md)(道具三視圖重建雙軌)、
> [B6](B6-three-camera-pipeline.md)(相機解耦)。

**🔑 關鍵字:** `B16`、`拆掉這張概念圖`、`concept→3D`、`三視圖重建`、`turnaround`、
`3/4 視角`、`像圖2有深度`、`柱子重建`、`FRONT plate → 3/4`

**狀態:🚧 草稿(2026-12-08 建檔)** —— 核心方法 + 逐字 prompt(螢幕截斷前段)已收;
**待補:截斷後的 prompt 原文、成品三圖、踩坑細節**。
此案原在 **B15 對話串**(火把柱 / 石柱模組)進行,因誤發他串,故另建 B16 收錄;
B14 / B15 的編號留給該串。

> 📖 **本檔結構:** 核心方法(拿了就用)→ 逐字 prompt → 踩坑 → 成品圖。

---

## 核心方法:雙圖「設計 vs 相機/深度」解耦

重建 3/4 視角最大的坑 = 拿另一根柱子當「深度參考」,結果**連它的設計 / 尖角 / 裝飾
一起吃進來**(樣式漂移)。解法:把「畫成什麼樣(設計)」與「從哪看 + 多厚(相機/深度)」
拆成兩張參考,並**明令只借其一**。

| 參考 | 角色 | 只借什麼 |
|---|---|---|
| **IMAGE 1** | 要重建的【正視 FRONT plate】 | **唯一設計來源** — identical design / heights / details |
| **IMAGE 2** | 另一根【不同】柱子的 3/4 視圖(綠底) | **只借相機角度 + 厚度**;`Ignore its design, spike horns and ornaments` |

**三個鎖:**
1. **設計鎖** — 設計、高度、細節 100% 來自 IMAGE 1。
2. **相機鎖** — 像 IMAGE 2 右半那樣旋轉約 35°(露正面 + 右側面),微俯視(看得到柱帽頂 + 火盆口)。
3. **深度鎖(治「太扁 / 太胖」)** — 側面寬 ≈ 正面寬 × 2,厚實方塊,不是薄片。

---

## 逐字 prompt(實跑原文 — 螢幕截斷前段)

> 🖼 餵圖:IMAGE 1 = 正視 plate;IMAGE 2 = 綠底 3/4 參考(不同柱)。

```text
IMAGE 1 is the FRONT plate of a stone pillar — this is the design to draw. IMAGE 2 shows a
DIFFERENT pillar; use its right half (the green-background 3/4 view) ONLY as a guide for the
camera angle and the depth. Ignore its design, spike horns and ornaments.

Render the pillar of IMAGE 1 — identical design, heights and details — as a single 3/4 view
like the right half of IMAGE 2: rotated about 35 degrees to show the front face and the right
side face, seen slightly from above so the top of the cap and the brazier rim are visible.

DEPTH: the pillar is a DEEP rectangular block — its side face is about TWICE as wide as its
front face, a thick solid block, not a
```
> ⚠️ **螢幕截圖到此截斷**(`...not a`)。截斷後原文**待補**
> (推測續接 `thin slab / flat relief`,以及可能的正交 / 背景 / 輸出比例鎖句)。

---

## 踩坑(待補 / 整理自實作歷程)

> 以下為歷程要點,**細節與對應圖待確認補齊**:
- **深度震盪(太矮太胖)** — 早期直接「深度照 IMAGE 2」→ 結果矮胖 + 相機太俯。
  解法見上〈深度鎖〉+ 相機近眼平 + 硬鎖 `identical heights / tall and slender / NOT shorter or wider`。
- **吃到參考樣式** — IMAGE 2 的尖角 / 裝飾被帶進來 → 加 `Ignore its design, spike horns and ornaments`,
  並把 IMAGE 2 角色限縮成「只借相機 + 深度」。
- 〔待補:其餘踩坑 / 失敗反例〕

---

## 成品圖(待補)

> 📸 入庫慣例:放 `docs/asset-cases/images/`,檔名前綴 `b16-*`。

| IMAGE 1 正視 plate | IMAGE 2 綠底 3/4 參考(不同柱) | 輸出 3/4 |
|---|---|---|
| _待補 `b16-front-plate.*`_ | _待補 `b16-ref-3q-green.*`_ | _待補 `b16-output-3q.*`_ |

---

## 📌 原始需求 / 叫用詞紀錄

> 使用者原話:「三視圖重建 請給我提示詞」;叫用詞「拆掉這張概念圖」「concept→3D」「三視圖重建」。
> 本案原應接在 **B15 對話串**(火把柱 / 石柱模組),因誤發他串,另建 B16 收錄(2026-12-08)。
