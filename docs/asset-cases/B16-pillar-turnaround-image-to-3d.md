# 實戰紀錄 — B16 哥德地城資產組:柱子三視圖重建 + 摳圖 + 去光鎖色(柱子 → 窗戶)

> 一條龍把一組哥德地城資產做成 3D/PBR 可用素材:
> **柱子正視 → 3/4 三視圖重建(concept→3D)** → **場景就地摳圖(保光影軌)** →
> **去光 + 鎖「柱子母色票」出 de-lit albedo**(供 image-to-3D / PBR 重打光)。
> 以**柱子**當全組的**母色票錨**,把骷髏 / 骷髏龕 / 窗框全部收斂成同一套石色。
> 對應工作流:`ai-media-generator`(concept→3D)+ [`asset-cutout`](../../.claude/skills/asset-cutout) +
> [SOP 去光→PBR](SOP-ai-delight-pbr.md)。**承 [B15 熔岩要塞牆 / 走廊柱](B15-lava-fortress-wall-corridor-pillars.md)**(已併入 main):
> B15 把 3ds Max 灰盒翻成地獄熔岩要塞,做出**正面牆 + 直向走道 + 柱子正面/3/4 設定稿 + de-lit**;
> 本案(B16)的**柱子 3/4 重建法、de-lit 雙軌、母色票**皆源自 B15,為其**下游延續**。B14/B15 編號留給該脈絡。
> 平台:Nano Banana(edit / I2I)/ Leonardo Image2Image(**Creativity 最低 ~0.2、Enhance·Style = None**)。

**🔑 關鍵字:** `B16`、`拆掉這張概念圖`、`concept→3D`、`三視圖重建`、`turnaround`、`3/4 視角`、
`像圖2有深度`、`雕像獨立`、`窗框獨立`、`de-lit`、`去光`、`鎖色票`、`柱子母色票`

**狀態:🟡 進行中(2026-12-08)** —— 摳圖 + 去光鎖色**三件實跑驗證**(骷髏 ✅ / 骷髏龕 ⚠️ / 窗框 ⚠️);
3/4 三視圖重建逐字 prompt **螢幕截斷**待補尾段。詳見各段。

> 📖 **本檔結構:** 總覽 → 一頁速查 → **Part A** 柱子三視圖重建 → **Part B** 場景摳圖 →
> **Part C** 去光鎖色 → 踩坑總整理 → 待補。

---

## 資產組總覽(柱子 → 窗戶)

| 資產 | 來源 | 摳圖(保光影) | 去光鎖色(de-lit albedo) | 狀態 |
|---|---|---|---|---|
| **柱子(火把柱)** | 母本 | — | 母色票錨 `#4D443A` | ✅ |
| **骷髏雕** | 地城場景 | `b16-skull-extracted` | `b16-skull-delit`(68 慘敗→69 修好) | ✅ |
| **骷髏龕(拱框+骷髏+底座)** | 地城場景 | `b16-shrine-extracted` | `b16-shrine-delit` | ⚠️ 可用,偏暗偏暖 |
| **哥德窗框** | 地城場景 | `b16-window-extracted` | `b16-window-delit` | ⚠️ 左右方向光待抹平 |

![柱子母本](images/b16-pillar-master.jpg)

---

## 🧭 一頁速查(症狀 → 解法)

| 症狀 | 解法 | 段落 |
|---|---|---|
| 3/4 重建「吃到參考柱的尖角/樣式」 | 雙圖解耦:IMAGE 2 `ONLY ... camera angle and depth. Ignore its design` | A |
| 3/4 重建太矮太胖 | 深度鎖(側面寬≈正面×2)+ 相機近眼平 + `identical heights / tall and slender` | A |
| 厚度(側面多厚)AI 壓不穩、紅框也不穩 | **別硬凹生圖 → 最終用 PS 合成**手動拉厚度 | A |
| 摳圖背景自動補場景 / 對稱化 | **逐項點名刪**(列點 > 泛詞);頑固用**紅框定位** | B |
| 去光後變**一塊扁平灰、紋理全失**(68) | `do NOT flatten / redraw as vector` + **保 texture/relief** + **有範圍色票** + **creativity 0.2**(69) | C3 |
| 去光後色偏(太橘/太暖) | 中性化給**有範圍 HEX 色票**,不是單一灰;殘留用補刀 pass | C |
| 整組石色不統一 | 全部鎖同一套**柱子母色票** `#4D443A`(SOP §4.3 配同場景色盤) | C1 |
| 去光後一側比另一側亮 | 殘留方向光;補刀「even the WHOLE frame to ONE uniform tone」 | C5 |

---

# Part A — 柱子 3/4 三視圖重建(concept→3D turnaround)

## 核心方法:雙圖「設計 vs 相機/深度」解耦

重建 3/4 最大的坑 = 拿另一根柱子當「深度參考」,結果**連它的設計 / 尖角 / 裝飾一起吃進來**。
解法:把「畫成什麼樣(設計)」與「從哪看 + 多厚(相機/深度)」拆成兩張參考,**明令只借其一**。

| 參考 | 角色 | 只借什麼 |
|---|---|---|
| **IMAGE 1** | 要重建的【正視 FRONT plate】 | **唯一設計來源** — identical design / heights / details |
| **IMAGE 2** | 另一根【不同】柱子的 3/4(綠底) | **只借相機角度 + 厚度**;`Ignore its design, spike horns and ornaments` |

**三鎖:**
1. **設計鎖** — 設計/高度/細節 100% 來自 IMAGE 1。
2. **相機鎖** — 像 IMAGE 2 右半旋轉約 35°(露正面+右側面),微俯視(見柱帽頂+火盆口)。
3. **深度鎖(治太扁/太胖)** — 側面寬 ≈ 正面寬 × 2,厚實方塊,不是薄片。

## 逐字 prompt(定版 — 取自 [B15](B15-lava-fortress-wall-corridor-pillars.md) §5.2)

> 🖼 餵圖:IMAGE 1 = 正視 plate(設計源);IMAGE 2 = 3/4 參考(不同柱,綠底)。
> 討論串貼的截圖是此版的改寫且被截斷;以下為 **B15 定版完整原文**。

```text
IMAGE 1 is the FRONT plate of a stone pillar — this is the design to draw. IMAGE 2 shows a
DIFFERENT pillar; use its right half (the 3/4 view) ONLY as a guide for the camera angle and
the depth. Ignore its design, its spike horns, its ornaments and its green background.

Render the pillar of IMAGE 1 — identical design, heights and details — as a single 3/4 view
like the right half of IMAGE 2: rotated about 35 degrees to show the front face and the right
side face, seen slightly from above so the top of the cap and the brazier rim are visible.

DEPTH: exactly like IMAGE 2 — a DEEP rectangular block whose side face is about TWICE as wide
as its front face. The cap, the stone shelf under the brazier, the moulding ring and the
stepped base wrap around the corner and run the full depth of the side face. The side face is
plain stacked stone blocks, receding in perspective, with no carvings.

FRONT FACE: the carved diamond panels, the horned brazier with its fire and the carved emblem
stay on the front face, at the same heights as in IMAGE 1; the brazier sticks out toward the
viewer, seen in 3/4.

Keep IMAGE 1's lighting, colours, dark exposure and painterly style — do not brighten.
Near-orthographic, no wide-angle distortion. Complete pillar, centred, nothing cropped.

BACKGROUND: keep exactly the same plain flat dark brown background as IMAGE 1 — same colour,
no gradient, no floor, no shadow. Do NOT use green.
```
> 要點(B15 §5.2):**`Do NOT use green` 必寫**(IMAGE 2 綠底會被連背景抄);燈柱版 FRONT FACE 換燈柱配件 + `NO brazier and NO open fire`;火盆版要寫明火盆下的厚石托 + 下垂托架。
> ⚠️ **厚度別信這段 prompt**:實測 AI(連 GEOMETRY-ONLY 加深 / 紅框指定)都壓不穩厚度 → **最終厚度一律 PS 合成**(見下〈柱子生成過程〉)。

## 柱子生成過程(3/4 重建迭代)

| 步驟 | 圖 | 說明 |
|---|---|---|
| IMAGE 1 正視 plate | ![front](images/b16-pillar-front-plate.jpg) | 設計來源(細長火把柱);唯一設計依據 |
| IMAGE 2 綠底 3/4 參考 | ![green](images/b16-pillar-ref-3q-green.webp) | **只借相機角度 + 厚度**,忽略其設計 / 尖角 |
| ❌ 白邊分裂 | ![split](images/b16-pillar-3q-split-fail.webp) | 寬畫布 + 高物件 → 左半留白;解法:輸出改**直幅**比例 |
| ❌ 矮胖 | ![stocky](images/b16-pillar-3q-stocky-fail.png) | 深度照 IMAGE 2 + 相機太俯 → 變矮胖;解法:深度鎖 + 相機近眼平 + 鎖細長 |
| ❌ 紅框指定厚度(不穩) | ![redbox](images/b16-pillar-3q-redbox.jpg) | 沿框畫紅線想鎖「要多厚」—— **實測不穩定**,厚度仍會漂,**不是可靠解** |
| ✅ 帶深度(最終 = PS 合成) | ![depth](images/b16-pillar-3q-depth.jpg) | 正面 + 右側面;**AI 怎麼下都壓不穩厚度 → 最後用 PS 手動把側面拉厚(零漂移)** |

> 💡 **厚度結論(重要):AI 擅長生 3/4 角度,但精準控「厚度(幾何)」就是不穩 —— 連紅框指定厚度都壓不住。**
> → 厚度一律用 **PS 合成 / 3D** 收(零漂移),別硬凹 AI;與 B2〈像素預算 Crop-Gen-Paste〉同理。

**原始截圖存證(prompt + 三縮圖):**

![3view 截圖](images/b16-3view-screenshot.png)

---

# Part B — 場景就地摳圖(image-grounded 保光影軌)

從同一張哥德地城場景,把**單一物件**獨立出來,**光源與構圖不動**(保光影軌,非去光)。

## 鐵律
- **image-grounded**:餵原圖,文字只寫「呈現方式」(視角/背景/保光),**絕不文字重述物件外觀**(會穩定漂移)。
- **列點刪 > 泛詞**:`remove everything else` 只會執行一半 → **逐項點名**要刪的場景物件(岩漿/火盆/柱/窗/符文…)。
- **整組件一起摳**:拱框+骷髏+底座要 `as ONE complete piece`,不然只摳到骷髏漏掉框。
- 頑固滲漏 → **紅框定位**:`Reproduce ONLY the content inside the red outline ... Do NOT draw the red line itself.`

## 逐字 prompt 模板(保光影軌)
```text
From the attached game-art image, extract ONLY the [ASSET] (as ONE complete piece). Keep it
EXACTLY as-is: same pose, same angle, same position and framing, same size, same baked lighting,
the same rim-glow and shadows, the same material and colours. Do NOT relight, do NOT re-orient,
do NOT redraw or restyle it — only isolate it.

Remove EVERYTHING else and replace it with an empty flat dark background: delete [逐項點名:
磚牆 / 岩漿 / 火盆 / 側柱 / 窗 / 符文 / 欄杆 ...]. Keep the [ASSET] complete, centered as it is,
nothing cropped, on a solid flat dark background.
```

## 摳圖成品(場景 → 獨立件)

| 資產 | 場景來源 | 獨立件 |
|---|---|---|
| 骷髏雕 | ![scene](images/b16-scene-skull.jpg) | ![skull](images/b16-skull-extracted.jpg) |
| 骷髏龕 | ![scene](images/b16-scene-shrine.jpg) | ![shrine](images/b16-shrine-extracted.jpg) |
| 窗框(連玻璃挖空=鏤空) | ![scene](images/b16-scene-window.jpg) | ![window](images/b16-window-extracted.jpg) |

> 窗框另一條要求:**不要牆也不要玻璃** → `remove the glass entirely, openings empty and hollow,
> background shows through, ONLY carved stone frame and tracery bars remain`。

---

# Part C — 去光 + 鎖柱子色票(de-lit → PBR albedo)

摳出的件帶著場景暖光,要放回**有暖光的引擎場景**重打光 → albedo 必須**去光 + 中性化**
(否則暖光 × 暖 albedo = 過飽和)。全組鎖**同一套柱子母色票**,石色才統一。詳見 [SOP 去光→PBR](SOP-ai-delight-pbr.md)。

## C1 母色票(從柱子抽出,= 全組目標)

![色票](images/b16-palette-swatch.png)

- **石材**:主色 `#4D443A`,塊面 `#332A21`–`#615549`,深縫不低於 `#241D17`,磨損高點不高於 `#746A61`(暖 taupe 灰石,R−B≈15)
- **鐵件(骷髏)**:比石材更冷更暗 `#232120`→`#514C47`
- **紅眼/寶石**:平光暗紅 `#6E201C`,**無 glow**(真發光留到 Step 2 emissive 貼圖,原圖先留著)

**母色票怎麼來的 — 柱子去光迭代:**

| ❌ 色偏漂移(無 seed) | ❌ 太飽和 | ✅ 中性化 | ✅ 保火盆金屬 |
|---|---|---|---|
| ![grey](images/b16-pillar-delit-drift-grey.png)<br>![warm](images/b16-pillar-delit-drift-warm.png) | ![sat](images/b16-pillar-delit-saturated-fail.png) | ![neutral](images/b16-pillar-delit-neutral.png) | ![metal](images/b16-pillar-delit-metal.png) |

> 踩坑:NB **無 seed** → 每次去光色偏不同(灰版 vs 暖版差很多)→ **鎖 HEX 色票**才穩;
> 「de-lit 還太鮮豔」(場景會有暖光)→ **中性化**;火盆要**保金屬材質**(與石材分開,metallic 分流)。
> 定版母本(正視 + 3/4)見本段最上 `b16-pillar-master`。

## C2 去光鐵律(本案最大教訓)

> **de-lit = 去光 + 保 albedo,不是壓成灰土。** 下面四條缺一就會像 68 那樣整個被重畫扁平:

1. **別寫** `flat / even / uniform brightness / 單一灰` → NB 會「重畫成一塊均勻灰」把紋理全殺掉。
2. **改寫** `shadowless, non-directional` + **明寫保留** `texture / cracks / relief / painterly material`。
3. **明令禁扁平**:`do NOT flatten / smooth / redraw as a flat vector / cartoon / sticker`。
4. **中性化給「有範圍的 HEX 色票」**(深縫→亮角),不是單一灰 → 保住立體明暗;**creativity 壓 0.2**(太高會整個重畫)。

## C3 踩坑:68 扁平慘敗 → 69 修好(骷髏)

| ❌ 68 去光慘敗(扁平向量、紋理全失) | ✅ 69 修好(保紋理 + 有範圍色票) |
|---|---|
| ![fail](images/b16-skull-delit-fail.png) | ![good](images/b16-skull-delit.png) |

> 68 元凶:prompt 寫了 `perfectly even, flat, shadowless` + `uniform brightness` + 單一 `iron-grey`
> → NB 當成「重畫成均勻灰色」,刻痕/石紋/立體起伏全抹掉。69 照 C2 四條改寫即修好
> (實測:背景 `61,61,61` 純平、值域 30→131 立體在、R−B≈13 與柱子同調)。

## C4 逐字 de-lit prompt

**① 骷髏(69 定版 — 保紋理 + 中性鐵灰範圍):**
```text
From the attached image, keep the horned demon-skull carving EXACTLY as-is — every horn, ridge,
crack, groove, the carved face and all the flame-like tendrils, and ALL of its sculpted surface
texture and painterly material detail — unchanged. This is a DE-LIGHT, the same way the stone
pillar was de-lit: ONLY neutralise the colour and remove the LIGHTING. Do NOT simplify, flatten,
smooth or redraw it.

Remove ONLY the lighting: the warm orange rim-light and edge-glow around the horns, tendrils and
face; the glow and bloom around the eyes; the strong directional highlights; the cast shadows;
and the dark vignette at the edges. Neutralise the warm orange cast to a neutral cool grey-iron
stone (no orange, no bronze, no warm tint).

CRITICAL — KEEP THE MATERIAL: this must stay a richly detailed, carved iron-stone surface with
all its cracks, pits, grain and relief, in the SAME painterly rendering style as the source. KEEP
the material's own light-to-dark value variation as flat ALBEDO — raised ridges and edges
naturally lighter, deep grooves and recesses naturally darker — NOT as lighting. Use a full
neutral range: deep recesses ~#1F2024, mid faces ~#3A3C40, raised ridges ~#55585E, worn high
points ~#6E7177.

Do NOT turn it into one uniform flat grey, do NOT redraw it as a flat vector / cartoon / sticker,
do NOT remove the texture or the carved detail. Keep the glowing red eyes as flat matte dark red
(no glow, no bloom). Same view, framing, position and scale. Shadowless, non-directional, neutral
— but fully textured and detailed. Clean de-lit albedo plate for PBR / image-to-3D.
```

**② 骷髏龕(去光 + 鎖柱子石票 + 鐵骷髏偏冷):**
```text
From the attached image, keep the gothic skull-shrine panel EXACTLY as-is — the pointed-arch
stone frame, the horned demon skull, the geometric engraved base panel, the diamond crest, the
three red gems, every brick, bevel, crack and groove, and ALL of its sculpted surface texture and
painterly material detail — unchanged. This is a DE-LIGHT, the same way the stone pillar was
de-lit: ONLY re-colour and remove the LIGHTING. Do NOT simplify, flatten, smooth or redraw it.

Remove ONLY the lighting: the warm orange rim-light and edge-glow on the arch, horns and
carvings; the glow and bloom around the eyes and the red gems; the directional highlights; every
cast shadow and ambient-occlusion darkening inside the arch recess, under the horns, between the
engraved chevrons and in the brick mortar; and the dark vignette at the edges.

RE-COLOUR THE STONE to match the reference pillar (it must read as the SAME stone): a neutral warm
taupe-grey — main/average ~#4D443A, block faces ranging #332A21 to #615549, deep mortar and
recesses no darker than #241D17, worn high points no brighter than #746A61. Apply to the whole
stone arch frame, the brick infill and the engraved base panel. Do NOT drift to pure grey, to
orange, or to red-brown.

The horned demon skull is IRON — a neutral dark gunmetal grey, slightly cooler and darker than
the stone (~#232120 in deep recesses to ~#514C47 on raised edges), clearly a harder metal but in
the same set. Make the red eyes and the three red gems FLAT matte dark red (~#6E201C) with NO
glow, NO bloom, NO light spill.

CRITICAL — KEEP THE MATERIAL: everything stays richly detailed carved stone and iron with all its
cracks, pits, grain and relief, in the SAME painterly style as the source. KEEP each material's
own light-to-dark value variation as flat ALBEDO — raised edges lighter, deep grooves darker —
NOT as lighting. Do NOT turn it into flat uniform colour, do NOT redraw as a flat vector / cartoon
/ sticker, do NOT remove texture or carved detail.

Same view, framing, position and scale. Shadowless, non-directional, even — but fully textured and
detailed. Put it on a flat even neutral grey background, no vignette. Clean de-lit albedo plate
for PBR / image-to-3D.
```

**③ 窗框(去光 + 鎖柱子石票,純石材):**
```text
From the attached image, keep the gothic window frame EXACTLY as-is — the pointed arch, the stone
tracery mullions, the quatrefoil, the sill, every stone block, bevel, crack and groove, and ALL
of its sculpted surface texture and painterly material detail — unchanged. This is a DE-LIGHT, the
same way the stone pillar was de-lit: ONLY re-colour and remove the LIGHTING. Do NOT simplify,
flatten, smooth or redraw it.

Remove ONLY the lighting: the warm orange directional light on the LEFT side of the arch and
tracery; the cool purple shadow on the RIGHT side; the directional highlights; every cast shadow
and ambient-occlusion darkening inside the tracery, the openings, under the arch and the sill; and
the dark vignette at the edges. Even the whole frame to one uniform un-lit tone, left to right.

RE-COLOUR THE STONE to match the reference pillar (it must read as the SAME stone): a neutral warm
taupe-grey — main/average ~#4D443A, block faces ranging #332A21 to #615549, deep mortar and
recesses no darker than #241D17, worn high points no brighter than #746A61. Uniform left-to-right
and top-to-bottom. Do NOT drift to pure grey, to orange, or to purple.

CRITICAL — KEEP THE MATERIAL: it stays richly detailed carved stone with all its cracks, pits,
grain and relief, in the SAME painterly style as the source. KEEP the stone's own light-to-dark
value variation as flat ALBEDO — raised edges lighter, deep grooves darker — NOT as lighting. Do
NOT turn it into flat uniform colour, do NOT redraw as a flat vector / cartoon / sticker, do NOT
remove texture or carved detail.

Keep the empty window openings as flat neutral background, no glass. Same view, framing, position
and scale. Shadowless, non-directional, even — but fully textured and detailed. Put it on a flat
even neutral grey background, no vignette. Clean de-lit albedo plate for PBR / image-to-3D.
```

**共用 negative:**
```text
warm orange glow, purple shadow, rim light, edge glow, cast shadows, ambient occlusion, vignette,
gradient, bloom, emissive glow, orange, bronze, red-brown, sepia, warm color cast, directional
light, flat vector, cartoon, sticker, smoothed, perspective, blurry, watermark, text
```

## C5 去光成品 + 實測數值

| 骷髏龕 de-lit | 窗框 de-lit |
|---|---|
| ![shrine delit](images/b16-shrine-delit.webp) | ![window delit](images/b16-window-delit.webp) |

**實測 QC(ImageMagick 點樣):**
- **骷髏 69** ✅ 紋理保住、背景 `61,61,61` 純平、值域 30→131、R−B≈13(與柱子同調)。
- **骷髏龕 72** ⚠️ 紋理 ✅、背景純平 ✅、寶石/眼 glow 壓下 ✅;但石材**偏暗偏暖**
  (主石 50–60 < 目標 77,拱頂 R−B≈29),鐵骷髏**沒做出比石材冷**。補刀:
  `match the reference pillar stone — lift value toward ~#4D443A, reduce warm lean, make the iron skull cooler/more neutral; keep all texture and value range.`
- **窗框 73** ⚠️ 紋理 ✅、窗洞鏤空 ✅、背景 `31,31,31` 純平 ✅、主石 `#4D4135`≈目標 ✅;
  但**右亮左暖**殘留方向光(右 jamb ~125 vs 左 ~28,右 R−B 到 42)。補刀:
  ```text
  Edit this plate: it still has a directional light — the RIGHT side is brighter and warmer than
  the LEFT. Even the WHOLE frame to ONE uniform flat tone (main ~#4D443A): bring the bright right
  side down to match the left, remove the right-to-left brightness-and-warmth gradient. KEEP all
  texture and the local value variation of each block; only remove the large-scale left-right
  gradient. Do NOT flatten the texture.
  ```

---

## 🔴 踩坑總整理

1. **去光扁平化(68)** — `flat/even/uniform` 字眼 + creativity 太高 → NB 整個重畫成扁平向量。
   解法:保 texture/relief + 有範圍色票 + 禁扁平 + creativity 0.2(= C2 四條)。**本案最大教訓。**
2. **整組石色不統一** — 各自去光會各漂各的(NB 無 seed)。解法:全部鎖同一套**柱子母色票** `#4D443A`。
3. **去光殘留方向光** — 一側偏亮偏暖(窗框 73)。解法:補刀「even the WHOLE frame to ONE uniform tone」,只除大範圍漸層、保局部紋理。
4. **摳圖自動補場景** — 泛詞刪不乾淨。解法:逐項點名 + 紅框定位。
5. **3/4 重建吃樣式 / 太矮胖** — 雙圖解耦 + `Ignore its design` + 深度鎖 + 相機近眼平。
6. **厚度 AI 控不穩(紅框指定也不穩)** — 別硬凹生圖,**最終厚度用 PS 合成 / 3D** 收(零漂移)。這是本案定論。

## 待補(TODO)

- [x] 3/4 三視圖重建 prompt **定版原文補齊**(取自 B15 §5.2)。
- [x] 補上 **B15 連結**(關聯案例;B16 = B15 下游)。
- [ ] 骷髏龕 72、窗框 73 跑**補刀**收斂到柱子色票 → 換上定版圖。
- [ ] 把「去光扁平化慘敗 → 修法」收進 [SOP 去光→PBR](SOP-ai-delight-pbr.md) 踩坑區(C2 四條)。
- [ ] 全組接 **Step 2 PBR 整套貼圖**(height→normal 派生→roughness→metallic hard-mask→AO)+ emissive(紅眼/寶石,用原圖)。
- [x] 柱子生成過程圖入庫(3/4 重建迭代 + 去光迭代,見 Part A / C1)。

---

## 🔗 相關連結 / Skill

**關聯案例 / SOP(repo 內):**
- [B15 熔岩要塞牆 / 走廊柱](B15-lava-fortress-wall-corridor-pillars.md) — **上游**:柱子設定稿 / 3/4 重建法 / de-lit / 母色票的源頭(3/4 prompt 定版見其 §5.2)
- [A5 古堡三視圖重建(道具)](A5-castle-turnaround-image-to-3d.md) — 保光影 → de-lit 雙軌、正交鎖、固定世界光
- [SOP AI 去光 → PBR](SOP-ai-delight-pbr.md) — 本案 Part C 的總則;**Step 2(出整套貼圖)接這**;§2.1b 收了本案「禁扁平」教訓
- [SOP 打光公式](SOP-style-relight.md) — 風格建檔 → 場景重打光
- [B2 灰盒模組管線](B2-greybox-module-pipeline.md)(Crop-Gen-Paste 像素預算)、[B9 樹資產重上色](B9-tree-trunk-restyle.md)(不改構圖 / 材質特寫)
- 索引:[README](README.md) · 統計:[STATS](../STATS.md) · 專案說明:[CLAUDE.md](../../CLAUDE.md)

**Skill / 工具:**
- Skill **`ai-media-generator`** — concept→3D / 三視圖重建 / de-lit(叫用詞:「拆掉這張概念圖」「三視圖重建」「de-lit」)
- Skill **`asset-cutout`** — 去背 / 保光影軌摳圖 / 紅框定位(叫用詞:「去背」「摳圖」「紅框」)
- 參考片段:[`concept-to-3d-v2.md`](../../.claude/skills/ai-media-generator/references/concept-to-3d-v2.md)(正交鎖 / 三視一致 / 紅框)、[`delight-pbr.md`](../../.claude/skills/ai-media-generator/references/delight-pbr.md)(去光自動片段)
- 工具:[`tools/pbr-derive/height_to_normal.py`](../../tools/pbr-derive/height_to_normal.py)(Step 2 normal 從 height 派生)

**🪄 日後複用:** 對 Claude 說「**照 B16**」「柱子三視圖 / 3/4 重建」「摳圖去光鎖色」,或先讀本檔再動手。

---

## 📌 原始需求 / 叫用詞紀錄

> 使用者原話:「三視圖重建 請給我提示詞」、「我要把雕像獨立出來 不改變光源跟構圖」、「我要做 de-lit」、
> 「依照圖1的色票 做圖2」、「幫我 b16 收錄柱子到窗戶」。
> 本案原應接在 **B15 對話串**(火把柱 / 石柱模組),因誤發他串,另建 B16 收錄(2026-12-08)。
> 圖皆取自該對話串、搬入 `images/b16-*`。
