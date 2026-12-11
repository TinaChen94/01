# LAVA_暖光切換v2(03_warm_light_toggle.py)— 熔岩要塞打光預演:古堡燈光換成「冷暗底 + 暖光點」(可切回)
#
# 做什麼:依 CASTAL_light 底下的 Collection 名稱,把燈分類後整批改顏色 / 強度,或關掉;
#         幾盞會發光的材質(窗光片、天花板發光片、中庭)也一起換。
#         第一次換之前,原本的顏色 / 強度 / 顯示狀態都記在物件身上,所以可以切回古堡原光。
#
# 用法:Blender → Scripting → 貼上 → Alt+P
#   MODE = "TOGGLE":每按一次切換一次(古堡原光 ⇄ 熔岩暖光)
#   改了 RULES 的顏色 / 倍率:先切回原光,再切一次暖光,新設定才會套上
#   ⚠️ 先另存副本(例如檔名加 _warmlight)。腳本不會自動存檔。

import bpy

MODE = "TOGGLE"     # TOGGLE / WARM / BACK
ROOT = "CASTAL_light"

# Collection 名稱含(不分大小寫): (目標 HEX, 強度倍率)   ;  "OFF" = 關掉
# 由上往下比對,先符合的先用(所以 wallfire_floor 要排在 wallfire 前面)
RULES = [
    # v2 原則(對照 2D 設定 + B15 Part 7):暗部維持冷紫,暖光只在光源附近 → 補光不能染暖
    ("roompointlight", ("#6A5A8A", 0.5)),   # 室內補光:原本飽和藍紫 → 降飽和的灰紫,強度減半
    ("ceiling",        ("#5E5578", 0.4)),   # 拱頂補光:暗灰紫(2D 拱頂是冷暗的)
    ("window_gobo",    ("#FF6A2A", 0.35)),  # 熔岩窗投影光:只在窗前一圈,不鋪滿整面牆
    ("windowlight",    ("#FF6A2A", 0.3)),   # 熔岩窗面光(Area,原本 16000 W 很強)
    ("wallfire_floor", ("#FF7800", 0.6)),   # 火盆往地面的光圈
    ("wallfire",       ("#FF8A3D", 1.0)),   # 火盆本體光
    ("patio",          "OFF"),              # 十字中庭月光 → 關(之後破屋頂再改破洞紅天光)
    ("flag_light",     "OFF"),              # 照旗子的燈 → 關
]

# 會發光的材質:材質名: 目標 HEX ; "OFF" = 不發光
EMISSIVE_RULES = {
    "WindowLight1F1":    "#FF6A2A",
    "WindowLight2F":     "#FF6A2A",
    "celling_plane_HA":  "#5E5578",
    "celling_plane_VA":  "#5E5578",
    "Patio_SM_TURN":     "OFF",
}

KEY = "lava_orig"   # 自訂屬性名:記原始值


def srgb_to_lin(v):
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4


def hex_to_lin(h):
    h = h.lstrip("#")
    return [srgb_to_lin(int(h[i:i + 2], 16) / 255.0) for i in (0, 2, 4)]


def rule_for(name):
    low = name.lower().replace(" ", "_")
    for key, rule in RULES:
        if key in low:
            return key, rule
    return None, None


def emission_inputs(node):
    """回傳 (顏色 socket, 強度 socket);Emission 節點或 Principled BSDF。"""
    if node.type == "EMISSION":
        return node.inputs.get("Color"), node.inputs.get("Strength")
    if node.type == "BSDF_PRINCIPLED":
        return node.inputs.get("Emission Color"), node.inputs.get("Emission Strength")
    return None, None


def is_warm_on():
    if any(KEY in d for d in bpy.data.lights):
        return True
    return any(KEY in o for o in bpy.data.objects)


# ---------- 換成暖光 ----------

def to_warm():
    root = bpy.data.collections.get(ROOT)
    if not root:
        print(f"⚠️ 找不到 Collection {ROOT}")
        return
    done_data, stats, unmatched = set(), {}, set()
    for col in [root] + list(root.children_recursive):
        key, rule = rule_for(col.name)
        for o in col.objects:
            if o.type != "LIGHT":
                continue
            if rule is None:
                unmatched.add(col.name)
                continue
            if rule == "OFF":
                if KEY not in o:
                    o[KEY] = {"hide_render": o.hide_render, "hide_viewport": o.hide_viewport}
                    o.hide_render = True
                    o.hide_viewport = True
                stats[key] = stats.get(key, 0) + 1
                continue
            d = o.data
            if d.name in done_data:
                stats[key] = stats.get(key, 0) + 1
                continue
            hex_, mult = rule
            if KEY not in d:
                d[KEY] = {"color": list(d.color), "energy": d.energy}
            d.color = hex_to_lin(hex_)
            d.energy = d[KEY]["energy"] * mult
            done_data.add(d.name)
            stats[key] = stats.get(key, 0) + 1

    print("\n=== 暖光:燈光 ===")
    for key, rule in RULES:
        n = stats.get(key, 0)
        desc = "關掉" if rule == "OFF" else f"{rule[0]}  強度 ×{rule[1]}"
        print(f"  {key:<16} {n:>4} 盞  → {desc}")
    if unmatched:
        print("  ⚠️ 沒有規則、維持原樣的 Collection:", ", ".join(sorted(unmatched)))

    print("=== 暖光:發光材質 ===")
    for mname, target in EMISSIVE_RULES.items():
        m = bpy.data.materials.get(mname)
        if not m or not m.node_tree:
            print(f"  - {mname}:找不到,略過")
            continue
        changed, linked = 0, 0
        for n in m.node_tree.nodes:
            col_in, str_in = emission_inputs(n)
            if not col_in or not str_in:
                continue
            if KEY not in n:
                n[KEY] = {"color": list(col_in.default_value), "strength": str_in.default_value}
            if target == "OFF":
                str_in.default_value = 0.0
                changed += 1
            elif col_in.is_linked:
                linked += 1          # 顏色接了貼圖/節點,不硬改
            else:
                col_in.default_value = (*hex_to_lin(target), 1.0)
                changed += 1
        note = f"(另有 {linked} 個顏色接了節點,未改)" if linked else ""
        print(f"  - {mname}:{'關掉' if target == 'OFF' else target}  改了 {changed} 處 {note}")

    print("\n>>> 現在:熔岩暖光(再按一次 Alt+P 切回古堡原光)")


# ---------- 切回原光 ----------

def to_back():
    nl = no = nn = 0
    for d in bpy.data.lights:
        if KEY in d:
            d.color = d[KEY]["color"]
            d.energy = d[KEY]["energy"]
            del d[KEY]
            nl += 1
    for o in bpy.data.objects:
        if KEY in o:
            o.hide_render = o[KEY]["hide_render"]
            o.hide_viewport = o[KEY]["hide_viewport"]
            del o[KEY]
            no += 1
    for m in bpy.data.materials:
        if not m.node_tree:
            continue
        for n in m.node_tree.nodes:
            if KEY in n:
                col_in, str_in = emission_inputs(n)
                if col_in and str_in:
                    col_in.default_value = n[KEY]["color"]
                    str_in.default_value = n[KEY]["strength"]
                del n[KEY]
                nn += 1
    print(f"\n=== 切回:{nl} 份燈光資料、{no} 盞關掉的燈、{nn} 個發光節點已還原 ===")
    print(">>> 現在:古堡原光(再按一次 Alt+P 切到熔岩暖光)")


def redraw():
    for win in bpy.context.window_manager.windows:
        for area in win.screen.areas:
            area.tag_redraw()


if MODE == "TOGGLE":
    to_back() if is_warm_on() else to_warm()
elif MODE == "WARM":
    if is_warm_on():
        print("已經是暖光;要套新設定請先 BACK")
    else:
        to_warm()
elif MODE == "BACK":
    to_back()
else:
    print("MODE 請填 TOGGLE / WARM / BACK")
redraw()

# 提醒:有 FINALVIEW_* 材質還在使用的話,是 C2 的 bake 預覽(舊古堡光影烘在上面),
#       打光預覽前請用 C2 的 03_toggle_view.py(MODE="RESTORE")切回原材質。
