# LAVA貼圖改色_v5改色材質切換(02_recolor_rename_textures.py)— 熔岩要塞打光預演:貼圖「改色 + 改名」+ 一鍵切換原圖/熔岩色(多資料夾)
#
# 做什麼:
#   1) 讀 SRC_DIRS(可多個資料夾)裡挑好的 Base_color / Emissive 貼圖
#   2) 換成目標色票(保留原圖明暗紋理,整張平均色對齊目標 HEX)
#   3) 另存到 OUT_DIR,檔名加 SUFFIX(例:M_WALL_Base_color_LAVA.png)— 原圖完全不動
#   4) MODE="RELINK" 時,把目前 .blend 裡用到這些圖的圖片節點改指向新檔
#
# 用法:Blender → Scripting → 貼上 → 確認 SRC_DIRS → 改 MODE → Alt+P
#   建議順序:EXPORT(先看輸出的圖)→ 滿意 → 另存 .blend 副本 → RELINK → Rendered 看
#   不用另外裝 Python:用 Blender 內建的 numpy 和圖片讀寫。
#   ⚠️ 不要跟 01_tint_basecolor.py 同時開(會換兩次色);用了 01 就先跑它的 REMOVE。
#
# MODE:
#   "TOGGLE"  ★ 預設:每按一次 Alt+P 切換一次(原圖 ⇄ 熔岩色),像材質預覽切換一樣
#   "EXPORT"  只產生改色檔到 OUT_DIR,不動 .blend
#   "RELINK"  產生(已存在就沿用)+ 場景圖片改指向新檔
#   "BACK"    場景圖片改回原檔(新檔留在 OUT_DIR,不刪)

import bpy
import os
import glob
import numpy as np

MODE = "TOGGLE"

# 原圖所在資料夾(依序找;同名檔以前面的為準)
SRC_DIRS = [
    r"D:\00_DHF_STAR\03_\textures",
    r"D:\00_DHF_STAR\03_\castal\wallA",   # 古堡地板(Floor_base color.jpg)
]
OUT_DIR = r"D:\00_DHF_STAR\03_\textures_lava"
SUFFIX = "_LAVA"
OVERWRITE = False  # False = 沿用 textures_lava 已做好的圖(快);改了色票要重做才改 True

# 檔名(不含副檔名): (目標 HEX(sRGB), 套用強度 0~1, 是否對齊平均亮度)
# 石材 = B16 柱子去光母色票 #4D443A;鐵件 = B16 鐵件區間
TARGETS = {
    "M_WALL_Base_color":    ("#4D443A", 1.0, True),   # ①
    "M_FLOOR_Base_color":   ("#3A332D", 1.0, True),   # ① 比牆暗一階
    "M_PILLAR_Base_color":  ("#4D443A", 1.0, True),   # ①
    "M_ARCH_Base_color":    ("#4D443A", 1.0, True),   # ②
    "M_CEI_Base_color":     ("#4D443A", 1.0, True),   # ②
    "M_BEAM_Base_color":    ("#4D443A", 1.0, True),   # ②
    "M_FENCE_Base_color":   ("#3A3633", 1.0, True),   # ③ 欄杆:冷、暗的鐵件色
    "M_WINDOW_Base_color":  ("#6E201C", 1.0, True),   # ③ 平光暗紅
    "M_WINDOW_Emissive":    ("#FF7A1E", 1.0, False),  # ③ 熔岩橘,只換色相、亮度不動
    "M_FOUTAIN_Base_color": ("#4D443A", 1.0, True),   # ④ 沒有噴泉可刪掉這行
    "M_ASSET_Base_color":   ("#4D443A", 0.6, False),  # ⑤ 多色混一張:只拉 60% 色相、亮度不動,保留部分原色差
    "Floor_base color":     ("#3A332D", 1.0, True),   # ① 場景實際看到的地板(castal\wallA,1024 jpg)
}

EXTS = (".png", ".tga", ".jpg", ".jpeg", ".tif", ".tiff", ".exr", ".bmp")
FORMAT = {".png": "PNG", ".tga": "TARGA", ".jpg": "JPEG", ".jpeg": "JPEG",
          ".tif": "TIFF", ".tiff": "TIFF", ".exr": "OPEN_EXR", ".bmp": "BMP"}
GAIN_RANGE = (0.2, 5.0)


def srgb_to_lin(c):
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def lin_to_srgb(c):
    c = np.clip(c, 0.0, 1.0)
    return np.where(c <= 0.0031308, c * 12.92, 1.055 * np.power(c, 1 / 2.4) - 0.055)


def hex_to_lin(h):
    h = h.lstrip("#")
    return srgb_to_lin(np.array([int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]))


def find_src(stem):
    for d in SRC_DIRS:
        for p in glob.glob(os.path.join(glob.escape(d), glob.escape(stem) + ".*")):
            if os.path.splitext(p)[1].lower() in EXTS:
                return p
    return None


def recolor(src, dst, hex_, fac, align):
    img = bpy.data.images.load(src, check_existing=False)
    try:
        w, h = img.size
        px = np.empty(w * h * 4, dtype=np.float32)
        img.pixels.foreach_get(px)
        px = px.reshape(-1, 4)
        is_float = img.is_float
    finally:
        bpy.data.images.remove(img)

    rgb = px[:, :3].astype(np.float64)
    lin = rgb if is_float else srgb_to_lin(rgb)
    v = lin.max(axis=1, keepdims=True)                  # 每個像素的明度(HSV Value)
    t = hex_to_lin(hex_)
    tinted = t * (v / max(t.max(), 1e-6))               # 換成目標色相/飽和度,明度照原圖
    out = (1 - fac) * lin + fac * tinted

    gain = 1.0
    if align:
        avg_v = float(v.mean())
        if avg_v > 1e-5:
            gain = float(np.clip(t.max() / avg_v, *GAIN_RANGE))
        out = out * gain                                # 整張平均色對齊目標 HEX

    px[:, :3] = out if is_float else lin_to_srgb(out)

    name = os.path.splitext(os.path.basename(dst))[0]
    new = bpy.data.images.new(name, w, h, alpha=True, float_buffer=is_float)
    try:
        new.pixels.foreach_set(px.ravel().astype(np.float32))
        new.filepath_raw = dst
        new.file_format = FORMAT.get(os.path.splitext(dst)[1].lower(), "PNG")
        new.save()
    finally:
        bpy.data.images.remove(new)
    return gain


def export():
    os.makedirs(OUT_DIR, exist_ok=True)
    done = {}
    print(f"\n=== 改色 + 改名:{len(SRC_DIRS)} 個來源資料夾 → {OUT_DIR} ===")
    for stem, (hex_, fac, align) in TARGETS.items():
        src = find_src(stem)
        if not src:
            print(f"  ⚠️ 找不到 {stem}.*,略過")
            continue
        ext = os.path.splitext(src)[1]
        dst = os.path.join(OUT_DIR, stem + SUFFIX + ext)
        if os.path.exists(dst) and not OVERWRITE:
            print(f"  = {os.path.basename(dst)} 已存在,沿用")
        else:
            gain = recolor(src, dst, hex_, fac, align)
            flag = "  ⚠️ 撞到增益上限,原圖跟目標色差很多" if gain in GAIN_RANGE else ""
            print(f"  ✓ {os.path.basename(src):<30} → {os.path.basename(dst):<36} {hex_}  增益 {gain:.2f}{flag}")
        done[os.path.normcase(os.path.abspath(src))] = dst
    print(f"完成 {len(done)} 張。原圖未改動。")
    return done


def relink(mapping):
    # mapping:原圖完整路徑 → 新檔;另備檔名對照,路徑寫法不同(相對/絕對、打包時的舊路徑)也抓得到
    by_name = {os.path.basename(k): v for k, v in mapping.items()}
    n, packed = 0, 0
    for img in bpy.data.images:
        if not img.filepath or img.get("lava_orig_path"):
            continue
        cur = os.path.normcase(os.path.abspath(bpy.path.abspath(img.filepath)))
        dst = mapping.get(cur) or by_name.get(os.path.basename(cur))
        if not dst:
            continue
        img["lava_orig_path"] = img.filepath
        img.filepath = dst
        if img.packed_file:
            # 打包在 .blend 裡的圖:改路徑沒用,要解除打包、改用新檔
            img.unpack(method="USE_ORIGINAL")
            packed += 1
        img.reload()
        print(f"  ↪ {img.name} → {os.path.basename(dst)}")
        n += 1
    print(f"=== RELINK:{n} 張圖片已改指向改色檔(其中 {packed} 張原本是打包的,已解除打包)===")
    print("切 Rendered 確認後再 Ctrl+S(請確認是副本檔)")
    if n == 0:
        print("  ⚠️ 0 張:可能已經 RELINK 過(要重來先跑 BACK),或場景裡的貼圖檔名跟 TARGETS 不同。")


def back():
    n = 0
    for img in bpy.data.images:
        orig = img.get("lava_orig_path")
        if orig:
            img.filepath = orig
            img.reload()
            del img["lava_orig_path"]
            n += 1
    print(f"=== BACK:{n} 張圖片改回原檔 ===")


def is_lava_on():
    return any(img.get("lava_orig_path") for img in bpy.data.images)


def redraw():
    for win in bpy.context.window_manager.windows:
        for area in win.screen.areas:
            area.tag_redraw()


if MODE == "TOGGLE":
    if is_lava_on():
        back()
        print("\n>>> 現在:原圖(再按一次 Alt+P 切回熔岩色)")
    else:
        relink(export())
        print("\n>>> 現在:熔岩色(再按一次 Alt+P 切回原圖)")
    redraw()
elif MODE == "EXPORT":
    export()
elif MODE == "RELINK":
    relink(export())
    redraw()
elif MODE == "BACK":
    back()
    redraw()
else:
    print("MODE 請填 TOGGLE / EXPORT / RELINK / BACK")
