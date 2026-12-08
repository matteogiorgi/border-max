"""Generate a minimal xfwm4 theme: flat 4 px border, no buttons, no title.

usage: python3 make-theme.py [NAME [ACTIVE_COLOR]]   (writes NAME/xfwm4/ in the current directory)
"""

import os, sys

NAME = sys.argv[1] if len(sys.argv) > 1 else "Border"
ACT = sys.argv[2] if len(sys.argv) > 2 else "#3B7DDD"
W = 4
H = W
BW = W
G = 0  # all sides equal, no buttons
C = {
    "active": dict(bg=ACT, pre="#5A95EA", prs="#2A64B8", fg="#FFFFFF"),
    "inactive": dict(bg="#6B6B6B", pre="#7E7E7E", prs="#595959", fg="#BDBDBD"),
}
D = NAME + "/xfwm4"
os.makedirs(D, exist_ok=True)


def xpm(name, w, h, pix, cols):
    keys = ".#"
    s = '/* XPM */\nstatic char *xpm[] = {\n"%d %d %d 1",\n' % (w, h, len(cols))
    s += ",\n".join('"%s c %s"' % (keys[i], c) for i, c in enumerate(cols))
    for y in range(h):
        s += ',\n"' + "".join(keys[pix(x, y)] for x in range(w)) + '"'
    open(f"{D}/{name}.xpm", "w").write(s + "\n};\n")


solid = lambda x, y: 0
x0 = (BW - G) // 2
y0 = (H - G) // 2


def inbox(x, y):
    return x0 <= x < x0 + G and y0 <= y < y0 + G


glyphs = {
    "hide": lambda x, y: x0 <= x < x0 + G and y0 + G - 2 <= y < y0 + G,
    "maximize": lambda x, y: inbox(x, y)
    and (x in (x0, x0 + G - 1) or y in (y0, y0 + 1, y0 + G - 1)),
    "maximize-toggled": lambda x, y: x0 + 1 <= x < x0 + G - 1
    and y0 + 1 <= y < y0 + G - 1
    and (x in (x0 + 1, x0 + G - 2) or y in (y0 + 1, y0 + 2, y0 + G - 2)),
    "close": lambda x, y: inbox(x, y)
    and (abs((x - x0) - (y - y0)) <= 0.5 or abs((x - x0) + (y - y0) - (G - 1)) <= 0.5),
}
for b in list(glyphs) + ["menu", "stick", "stick-toggled", "shade", "shade-toggled"]:
    glyphs[b] = lambda x, y: False
for st, c in C.items():
    for p, w, h in [
        ("left", W, 16),
        ("right", W, 16),
        ("bottom", 16, W),
        ("bottom-left", W, W),
        ("bottom-right", W, W),
        ("top-left", W, H),
        ("top-right", W, H),
    ] + [(f"title-{i}", 16, H) for i in range(1, 6)]:
        xpm(f"{p}-{st}", w, h, solid, [c["bg"]])
    for b, g in glyphs.items():
        f = lambda x, y, g=g: 1 if g(x, y) else 0
        if st == "active":
            xpm(f"{b}-active", BW, H, f, [c["bg"], c["fg"]])
            xpm(f"{b}-prelight", BW, H, f, [c["pre"], c["fg"]])
            xpm(f"{b}-pressed", BW, H, f, [c["prs"], c["fg"]])
        else:
            xpm(f"{b}-inactive", BW, H, f, [c["bg"], c["fg"]])
open(f"{D}/themerc", "w").write(f"""# Border - minimal xfwm4 theme
button_layout=|
button_offset=2
button_spacing=0
full_width_title=true
show_app_icon=false
title_alignment=left
title_shadow_active=false
title_shadow_inactive=false
title_vertical_offset_active=0
title_vertical_offset_inactive=0
active_text_color={C['active']['bg']}
inactive_text_color={C['inactive']['bg']}
""")
