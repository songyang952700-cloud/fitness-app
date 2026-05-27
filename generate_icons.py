"""生成 PWA 图标：192x192 + 512x512，渐变橙背景+哑铃图案"""
from PIL import Image, ImageDraw
import math, os

OUT = r"C:\Users\宋阳\WorkBuddy\2026-05-27-11-43-22\fitness-pwa\icons"
os.makedirs(OUT, exist_ok=True)

def draw_icon(size):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    s = size  # shorthand

    # 圆角矩形背景 - 渐变橙色
    # 先画圆角矩形底
    r = size // 6
    d.rounded_rectangle([(2, 2), (s-2, s-2)], radius=r, fill=(255, 107, 53, 255))

    # 白色哑铃图案
    w = (255, 255, 255, 255)
    cx, cy = s // 2, s // 2    # 中心
    bar_w = int(s * 0.38)       # 杆长
    bar_h = int(s * 0.06)       # 杆宽
    plate_w = int(s * 0.16)     # 铃片宽
    plate_h = int(s * 0.28)     # 铃片高
    gap = int(s * 0.04)         # 杆与铃片间隙

    # 杆子
    bar_left = cx - bar_w // 2
    bar_right = cx + bar_w // 2
    bar_top = cy - bar_h // 2
    bar_bottom = cy + bar_h // 2
    d.rectangle([(bar_left, bar_top), (bar_right, bar_bottom)], fill=w)

    # 左铃片
    l_plate_l = bar_left - gap - plate_w
    l_plate_t = cy - plate_h // 2
    l_plate_b = cy + plate_h // 2
    d.rounded_rectangle([(l_plate_l, l_plate_t), (bar_left - gap, l_plate_b)], radius=s//30, fill=w)

    # 右铃片
    r_plate_l = bar_right + gap
    r_plate_t = cy - plate_h // 2
    r_plate_b = cy + plate_h // 2
    d.rounded_rectangle([(r_plate_l, r_plate_t), (r_plate_l + plate_w, r_plate_b)], radius=s//30, fill=w)

    path = os.path.join(OUT, f"icon-{size}.png")
    img.save(path)
    print(f"  {path} ({size}x{size})")

draw_icon(192)
draw_icon(512)
print("\nPWA 图标生成完毕！")
