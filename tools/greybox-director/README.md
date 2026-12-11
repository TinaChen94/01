# 灰盒導演台（greybox-director）

概念圖 → 3D 灰盒 → 對位驗收 → 輸出底圖 / 模型 的單檔網頁工具。逐關學著做。

| 關卡 | 內容 | 狀態 |
|---|---|---|
| M1 | 左右對照框架：參考圖 / 3D 同比例、三分線、焦段（36mm 垂直片幅）、疊圖、複製為 Blender 相機 | ✅ |
| M2 | 場景清單：JSON 規則（repeat / mirrorX / scatter）、9 組集合開關、集合分色、點選查規則、頁內改清單重建 | ✅ |
| M3 | 相機對位：點選建立錨點、Levenberg–Marquardt 反解（位置/方向/焦段，可鎖焦段）、錨點誤差表與綠黃紅燈 | ✅ |
| M4 | 檢視模式：材質/白模/剪影/集合分色/結構線框/投影原圖（含深度遮擋）＋ Notan 灰階/2 階/3 階（SVG 濾鏡，兩邊同門檻） | ✅ |
| M5 | 輸出：鏡頭書籤（1–9）、paintover 底圖包 zip（beauty/clay/notan/depth/normal/seg/lineart＋相機＋Blender 腳本）、2×2 聯排、目前畫面 PNG、GLB（含 RefCamera，包在 zip） | ✅ |
| M6 | 匯入模型：GLB / glTF（含外部 .bin、貼圖）/ OBJ / FBX，頂層物件自動成集合，縮放 ×0.01–×100、置中落地、鏡頭對準；可直接用錨點反解與輸出 | ✅ |

- `greybox-director.html`：成品，雙擊即開（需連網載入 three.js r147、JSZip）；本機開啟時下載直接存檔，claude.ai artifact 內走平台的下載確認
- `src/m1~m6-template.html`：各關原始碼，`__REF__` 會被替換成內嵌的參考圖（練習題用 `docs/asset-cases/images/b15-15-corridor-concept.jpg`）
