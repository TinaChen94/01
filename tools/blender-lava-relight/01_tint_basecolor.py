# 01_tint_basecolor.py — 熔岩要塞打光預演:共用材質「底色換色」(可撤回,不改貼圖檔)
#
# 做什麼:在每顆共用材質(M_WALL、M_PILLAR…)的 Base_color 圖片節點後面,
#         插一顆 LAVA_TINT 節點群組:
#           1) 色相/飽和度換成目標色票(Mix = Color 模式,保留原圖明暗紋理)
#           2) 自動算增益,讓整張貼圖的「平均色」對到目標 HEX(類似 PS Match Color)
#         Emissive 貼圖(M_WINDOW)另外換成熔岩橘。
#
# 用法:Blender → Scripting → 貼上 → 改 MODE → Alt+P
#   ⚠️ 先「另存副本」,確認標題列是新檔名再跑。腳本不會自動存檔,滿意了自己 Ctrl+S。
#
# MODE:
#   "APPLY"  插入 / 更新換色節點(可重複跑;改了色票再跑一次就會更新)
#   "OFF"    全部暫停(節點靜音 = 看回原色,用來前後對照)
#   "ON"     恢復換色
#   "REMOVE" 刪掉全部換色節點,連線接回原狀
#
# Blender 4.x(4.5 實測對象)。

import bpy
import numpy as np

MODE = "APPLY"

# 材質名: (目標 HEX(sRGB), 套用強度 0~1, 是否自動對齊平均亮度)
# 石材主色 = B16 柱子母色票 #4D443A(暖 taupe 灰石,去光後的 albedo,不是 2D 打光後的顏色)
BASE_TARGETS = {
    "M_WALL":    ("#4D443A", 1.0, True),
    "M_PILLAR":  ("#4D443A", 1.0, True),
    "M_ARCH":    ("#4D443A", 1.0, True),
    "M_BEAM":    ("#4D443A", 1.0, True),
    "M_CEI":     ("#4D443A", 1.0, True),
    "M_FOUTAIN": ("#4D443A", 1.0, True),
    "M_FLOOR":   ("#3A332D", 1.0, True),   # 地板比牆暗一階
    "M_FENCE":   ("#3A3633", 1.0, True),   # 欄杆 / 鐵件:比石材更冷更暗(B16 鐵件區間)
    "M_WINDOW":  ("#6E201C", 1.0, True),   # 窗底色:平光暗紅;發光交給下面的 Emissive
}

# Emissive 貼圖:只換色相,不對齊亮度(亮度由材質的 Emission Strength 管)
EMISSIVE_TARGETS = {
    "M_WINDOW":  ("#FF7A1E", 1.0, False),  # 熔岩玻璃橘
}

# 不換色的材質(旗子、地毯、金飾等多色物件,硬換會糊成一色)
SKIP = ["M_ASSET"]

BASE_KEYS = ["base_color", "basecolor", "albedo", "diffuse"]
EMISSIVE_KEYS = ["emissive", "emission"]

GROUP = "LAVA_TINT"
TAG = "lava_tint"          # 節點自訂屬性:記這顆是腳本插的
GAIN_RANGE = (0.2, 5.0)    # 自動增益的上下限,防止全黑 / 爆白圖算出離譜值


# ---------- 色彩工具 ----------

def srgb_to_lin(c):
    c = np.asarray(c, dtype=np.float64)
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def hex_to_lin(h):
    h = h.lstrip("#")
    rgb = [int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    return [float(v) for v in srgb_to_lin(rgb)]


def avg_value_lin(img):
    """貼圖在 shader 裡(線性)的平均 HSV Value = 平均 max(R,G,B)。"""
    n = len(img.pixels)
    if n == 0:
        return None
    px = np.empty(n, dtype=np.float32)
    img.pixels.foreach_get(px)
    rgb = px.reshape(-1, 4)[::7, :3]          # 抽樣,4K 圖也只要一兩秒
    if img.colorspace_settings.name.lower().startswith("srgb") and not img.is_float:
        rgb = srgb_to_lin(rgb)
    v = float(np.max(rgb, axis=1).mean())
    return v if v > 1e-5 else None


# ---------- 節點群組 ----------

def ensure_group():
    g = bpy.data.node_groups.get(GROUP)
    if g:
        return g
    g = bpy.data.node_groups.new(GROUP, "ShaderNodeTree")
    itf = g.interface
    itf.new_socket("Color", in_out="INPUT", socket_type="NodeSocketColor")
    itf.new_socket("Target", in_out="INPUT", socket_type="NodeSocketColor")
    fac = itf.new_socket("Fac", in_out="INPUT", socket_type="NodeSocketFloat")
    fac.default_value, fac.min_value, fac.max_value = 1.0, 0.0, 1.0
    gain = itf.new_socket("Gain", in_out="INPUT", socket_type="NodeSocketFloat")
    gain.default_value, gain.min_value, gain.max_value = 1.0, 0.0, 10.0
    itf.new_socket("Color", in_out="OUTPUT", socket_type="NodeSocketColor")

    nodes, links = g.nodes, g.links
    gi = nodes.new("NodeGroupInput");  gi.location = (-500, 0)
    go = nodes.new("NodeGroupOutput"); go.location = (300, 0)

    mix = nodes.new("ShaderNodeMix"); mix.location = (-250, 0)
    mix.data_type = "RGBA"
    mix.blend_type = "COLOR"            # 取 Target 的色相+飽和度,保留原圖明度(紋理不會被抹平)
    scale = nodes.new("ShaderNodeVectorMath"); scale.location = (50, 0)
    scale.operation = "SCALE"

    # ShaderNodeMix(RGBA)socket 索引:0=Factor、6=A 色、7=B 色;輸出 2=Result 色
    links.new(gi.outputs["Fac"], mix.inputs[0])
    links.new(gi.outputs["Color"], mix.inputs[6])
    links.new(gi.outputs["Target"], mix.inputs[7])
    links.new(mix.outputs[2], scale.inputs[0])
    links.new(gi.outputs["Gain"], scale.inputs["Scale"])
    links.new(scale.outputs["Vector"], go.inputs["Color"])
    return g


# ---------- 材質處理 ----------

def match_material(mat_name, table):
    for key in table:
        if mat_name == key or mat_name.startswith(key + "."):
            return key
    return None


def find_tex_nodes(mat, keys):
    out = []
    for n in mat.node_tree.nodes:
        if n.type != "TEX_IMAGE" or not n.image:
            continue
        name = (n.image.name + " " + bpy.path.basename(n.image.filepath)).lower()
        if any(k in name for k in keys):
            out.append(n)
    return out


def tint_nodes(mat):
    if not mat.use_nodes or not mat.node_tree:
        return []
    return [n for n in mat.node_tree.nodes if n.get(TAG)]


def apply_one(mat, tex, target_hex, fac, align, label):
    nt = mat.node_tree
    src = tex.outputs["Color"]
    existing = [l.to_node for l in src.links if l.to_node.get(TAG)]
    if existing:
        gn = existing[0]
    else:
        targets = [l.to_socket for l in src.links]
        if not targets:
            return None                      # 這張圖沒接到任何地方,略過
        gn = nt.nodes.new("ShaderNodeGroup")
        gn.node_tree = ensure_group()
        gn[TAG] = True
        gn.location = (tex.location.x + 300, tex.location.y)
        gn.width = 160
        for l in list(src.links):
            nt.links.remove(l)
        nt.links.new(src, gn.inputs["Color"])
        for s in targets:
            nt.links.new(gn.outputs["Color"], s)

    lin = hex_to_lin(target_hex)
    gn.label = f"{label} → {target_hex}"
    gn.mute = False
    gn.inputs["Target"].default_value = (*lin, 1.0)
    gn.inputs["Fac"].default_value = fac

    gain = 1.0
    v = avg_value_lin(tex.image) if align else None
    if v:
        # Color 模式後,平均 Value 不變、色相換成目標 → 乘上 max(目標)/平均Value,平均色就對到目標
        gain = float(np.clip(max(lin) / v, *GAIN_RANGE))
    gn.inputs["Gain"].default_value = gain
    return v, gain


def run_apply():
    rows = []
    for mat in bpy.data.materials:
        if not mat.use_nodes or not mat.node_tree:
            continue
        if match_material(mat.name, {k: 0 for k in SKIP}):
            continue
        for table, keys, label in ((BASE_TARGETS, BASE_KEYS, "底色"),
                                   (EMISSIVE_TARGETS, EMISSIVE_KEYS, "發光")):
            key = match_material(mat.name, table)
            if not key:
                continue
            hex_, fac, align = table[key]
            texs = find_tex_nodes(mat, keys)
            if not texs:
                rows.append((mat.name, label, "⚠️ 找不到貼圖節點", "", ""))
                continue
            for tex in texs:
                res = apply_one(mat, tex, hex_, fac, align, label)
                if res is None:
                    rows.append((mat.name, label, tex.image.name, "未連線,略過", ""))
                    continue
                v, gain = res
                rows.append((mat.name, label, tex.image.name,
                             f"{v:.3f}" if v else "-", f"{gain:.2f}"))
    print("\n=== LAVA_TINT APPLY ===")
    print(f"{'材質':<14}{'類型':<6}{'貼圖':<32}{'原平均V':<10}增益")
    for r in rows:
        print(f"{r[0]:<14}{r[1]:<6}{r[2]:<32}{r[3]:<10}{r[4]}")
    print("增益接近 0.2 或 5.0 = 撞到上限,該材質的目標色跟原圖差很多,檢查一下。")
    print("滿意了記得 Ctrl+S(請確認是副本檔)。")


def run_mute(state):
    count = 0
    for mat in bpy.data.materials:
        for n in tint_nodes(mat):
            n.mute = state
            count += 1
    print(f"=== LAVA_TINT {'OFF(原色)' if state else 'ON(換色)'}:{count} 顆節點 ===")


def run_remove():
    count = 0
    for mat in bpy.data.materials:
        nt = mat.node_tree if mat.use_nodes else None
        for n in tint_nodes(mat):
            src = n.inputs["Color"].links[0].from_socket if n.inputs["Color"].links else None
            targets = [l.to_socket for l in n.outputs["Color"].links]
            nt.nodes.remove(n)
            if src:
                for s in targets:
                    nt.links.new(src, s)
            count += 1
    g = bpy.data.node_groups.get(GROUP)
    if g and g.users == 0:
        bpy.data.node_groups.remove(g)
    print(f"=== LAVA_TINT REMOVE:刪除 {count} 顆,連線已接回原貼圖 ===")


if MODE == "APPLY":
    run_apply()
elif MODE == "OFF":
    run_mute(True)
elif MODE == "ON":
    run_mute(False)
elif MODE == "REMOVE":
    run_remove()
else:
    print("MODE 請填 APPLY / OFF / ON / REMOVE")
