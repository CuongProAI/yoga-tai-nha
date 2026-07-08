# -*- coding: utf-8 -*-
"""Vẽ bộ tranh thiền tối giản cho website Hà An Yoga (PIL, không cần numpy)."""
import math
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = "/Users/macbook/Desktop/AI KOL/YOGA/img"
SS = 2  # hệ số siêu lấy mẫu để nét mượt


# ---------- tiện ích ----------
def vgrad(w, h, stops):
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / (h - 1)
        col = stops[-1][1]
        for i in range(len(stops) - 1):
            p0, c0 = stops[i]
            p1, c1 = stops[i + 1]
            if p0 <= t <= p1:
                f = (t - p0) / (p1 - p0) if p1 > p0 else 0
                col = tuple(int(c0[k] + (c1[k] - c0[k]) * f) for k in range(3))
                break
        d.line([(0, y), (w, y)], fill=col)
    return img


def glow(size, color, max_alpha):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    steps = 42
    for i in range(steps, 0, -1):
        r = (size / 2) * i / steps
        a = int(max_alpha * ((1 - i / steps) ** 1.9))
        if a <= 0:
            continue
        d.ellipse([size / 2 - r, size / 2 - r, size / 2 + r, size / 2 + r],
                  fill=color + (a,))
    return img.filter(ImageFilter.GaussianBlur(size / 26))


def paste_glow(base, g, cx, cy):
    base.alpha_composite(g, (int(cx - g.width / 2), int(cy - g.height / 2)))


def ridge(w, h, base_y, amp, color, phase):
    pts = []
    n = 72
    for i in range(n + 1):
        t = i / n
        y = base_y + amp * (0.55 * math.sin(2 * math.pi * t * 1.1 + phase)
                            + 0.30 * math.sin(2 * math.pi * t * 2.7 + phase * 2.3)
                            + 0.15 * math.sin(2 * math.pi * t * 5.3 + phase * 4.1))
        pts.append((w * t, y))
    pts += [(w, h), (0, h)]
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(layer).polygon(pts, fill=color + (255,))
    return layer


def mist(w, h, y, band_h, alpha):
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([-w * 0.3, y - band_h / 2, w * 1.3, y + band_h / 2],
              fill=(233, 228, 212, alpha))
    return layer.filter(ImageFilter.GaussianBlur(band_h / 2.5))


def meditator(height_px, color):
    """Bóng người ngồi thiền, canvas vuông trong suốt; 'mặt đất' ở y=720/1000."""
    S = int(height_px * 1000 / 505)
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    u = S / 1000
    c = color + (255,)

    def ell(cx, cy, rx, ry):
        d.ellipse([(cx - rx) * u, (cy - ry) * u, (cx + rx) * u, (cy + ry) * u], fill=c)

    ell(500, 640, 260, 80)          # chân xếp bằng
    ell(500, 490, 118, 160)         # thân
    ell(500, 277, 62, 62)           # đầu
    d.line([(405 * u, 400 * u), (315 * u, 590 * u)], fill=c, width=int(40 * u))
    d.line([(595 * u, 400 * u), (685 * u, 590 * u)], fill=c, width=int(40 * u))
    ell(405, 400, 20, 20)           # vai
    ell(595, 400, 20, 20)
    ell(315, 590, 28, 28)           # tay đặt gối
    ell(685, 590, 28, 28)
    return img, int(720 * u)        # trả về ảnh + toạ độ mặt đất trong canvas


def tree_figure(height_px, color):
    """Bóng người đứng thế cây (vrksasana); 'mặt đất' ở y=830/1000."""
    S = int(height_px * 1000 / 700)
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    u = S / 1000
    c = color + (255,)

    def ell(cx, cy, rx, ry):
        d.ellipse([(cx - rx) * u, (cy - ry) * u, (cx + rx) * u, (cy + ry) * u], fill=c)

    def seg(x0, y0, x1, y1, w):
        d.line([(x0 * u, y0 * u), (x1 * u, y1 * u)], fill=c, width=int(w * u))
        r = w / 2
        ell(x0, y0, r, r)
        ell(x1, y1, r, r)

    seg(500, 560, 500, 820, 46)     # chân trụ
    ell(500, 430, 100, 150)         # thân
    seg(500, 268, 500, 305, 30)     # cổ
    ell(500, 222, 50, 50)           # đầu
    seg(505, 585, 632, 640, 42)     # đùi gập
    seg(632, 640, 515, 692, 36)     # cẳng chân gập
    seg(442, 350, 402, 235, 32)     # tay trái: vai -> khuỷu (cong ra ngoài)
    seg(402, 235, 482, 148, 28)     # tay trái: khuỷu -> bàn tay
    seg(558, 350, 598, 235, 32)     # tay phải: vai -> khuỷu
    seg(598, 235, 518, 148, 28)     # tay phải: khuỷu -> bàn tay
    ell(500, 128, 26, 34)           # hai bàn tay chắp trên đầu
    return img, int(830 * u)


def vignette(w, h, alpha):
    m = Image.new("L", (256, 256), 0)
    dm = ImageDraw.Draw(m)
    steps = 40
    for i in range(steps):
        a = int(alpha * (i / steps) ** 2)
        r = 180 - i * (60 / steps)
        dm.ellipse([128 - r * 1.4, 128 - r * 1.4, 128 + r * 1.4, 128 + r * 1.4],
                   outline=None, fill=None)
    # đơn giản hoá: dùng radial gradient dựng sẵn
    g = Image.radial_gradient("L").resize((w, h))
    g = g.point(lambda v: int(min(255, max(0, (v - 120)) * alpha / 135)))
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    black = Image.new("RGBA", (w, h), (5, 9, 7, 255))
    layer.paste(black, (0, 0), g)
    return layer


def grain(img, alpha=10):
    n = Image.effect_noise(img.size, 28).convert("L")
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    white = Image.new("RGBA", img.size, (255, 255, 255, alpha))
    layer.paste(white, (0, 0), n.point(lambda v: v // 3))
    img.alpha_composite(layer)
    return img


def birds(d, cx, cy, s, color, alpha=200):
    c = color + (alpha,)
    for dx, dy, k in [(0, 0, 1.0), (2.2 * s, -0.8 * s, 0.75), (-2.0 * s, 1.1 * s, 0.6)]:
        x, y, r = cx + dx, cy + dy, s * k
        d.arc([x - r, y - r * 0.9, x, y + r * 0.9], 200, 330, fill=c, width=max(2, int(r / 6)))
        d.arc([x, y - r * 0.9, x + r, y + r * 0.9], 210, 340, fill=c, width=max(2, int(r / 6)))


# ---------- 1. HERO: bình minh thiền định ----------
def make_hero():
    W, H = 1400 * SS, 1750 * SS
    sky = vgrad(W, H, [
        (0.00, (9, 15, 12)),
        (0.38, (20, 33, 24)),
        (0.60, (54, 62, 37)),
        (0.74, (146, 105, 52)),
        (0.90, (206, 156, 84)),
        (1.00, (228, 178, 93)),
    ]).convert("RGBA")

    sun_cx, sun_cy = W * 0.5, H * 0.63
    paste_glow(sky, glow(int(W * 1.5), (242, 206, 138), 120), sun_cx, sun_cy)

    sky.alpha_composite(ridge(W, H, H * 0.68, H * 0.022, (24, 39, 30), 1.3))
    sky.alpha_composite(mist(W, H, H * 0.70, H * 0.05, 26))
    sky.alpha_composite(ridge(W, H, H * 0.74, H * 0.030, (17, 29, 21), 4.1))
    sky.alpha_composite(mist(W, H, H * 0.765, H * 0.045, 22))

    # mặt trời sau lưng người
    sun_r = W * 0.165
    sun = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sun).ellipse(
        [sun_cx - sun_r, sun_cy - sun_r, sun_cx + sun_r, sun_cy + sun_r],
        fill=(242, 206, 138, 235))
    sky.alpha_composite(sun.filter(ImageFilter.GaussianBlur(3 * SS)))

    sky.alpha_composite(ridge(W, H, H * 0.82, H * 0.020, (11, 19, 14), 2.6))

    fig, ground = meditator(int(H * 0.30), (8, 14, 10))
    px = int(W * 0.5 - fig.width / 2)
    py = int(H * 0.845 - ground)
    sky.alpha_composite(fig, (px, py))

    sky.alpha_composite(vignette(W, H, 85))
    sky = grain(sky)
    sky.convert("RGB").resize((1400, 1750), Image.LANCZOS).save(
        f"{OUT}/hero-zen.jpg", quality=88)
    print("hero-zen.jpg OK")


# ---------- 2. HLV: thế cây dưới trăng ----------
def make_coach():
    W, H = 1000 * SS, 1250 * SS
    sky = vgrad(W, H, [
        (0.00, (12, 19, 14)),
        (0.45, (21, 34, 25)),
        (0.78, (38, 54, 37)),
        (1.00, (52, 68, 46)),
    ]).convert("RGBA")

    moon_cx, moon_cy, moon_r = W * 0.72, H * 0.19, W * 0.085
    paste_glow(sky, glow(int(W * 0.9), (233, 228, 212), 95), moon_cx, moon_cy)
    d = ImageDraw.Draw(sky)
    d.ellipse([moon_cx - moon_r, moon_cy - moon_r, moon_cx + moon_r, moon_cy + moon_r],
              fill=(233, 228, 212, 240))

    # vài ngôi sao nhỏ
    for sx, sy, sr, sa in [(0.15, 0.10, 2.4, 150), (0.30, 0.22, 1.8, 110),
                           (0.55, 0.08, 2.0, 130), (0.86, 0.34, 1.6, 100),
                           (0.08, 0.30, 1.6, 90)]:
        r = sr * SS
        d.ellipse([W * sx - r, H * sy - r, W * sx + r, H * sy + r],
                  fill=(233, 228, 212, sa))

    sky.alpha_composite(ridge(W, H, H * 0.72, H * 0.024, (22, 36, 27), 2.2))
    sky.alpha_composite(mist(W, H, H * 0.74, H * 0.05, 24))
    sky.alpha_composite(ridge(W, H, H * 0.80, H * 0.026, (15, 26, 19), 5.0))
    sky.alpha_composite(mist(W, H, H * 0.82, H * 0.04, 18))
    sky.alpha_composite(ridge(W, H, H * 0.88, H * 0.018, (10, 18, 13), 0.7))

    # quầng sáng trăng hắt sau lưng để bóng người nổi bật
    paste_glow(sky, glow(int(W * 0.72), (233, 228, 212), 62), W * 0.42, H * 0.62)

    fig, ground = tree_figure(int(H * 0.46), (6, 10, 8))
    px = int(W * 0.42 - fig.width / 2)
    py = int(H * 0.905 - ground)
    sky.alpha_composite(fig, (px, py))

    sky.alpha_composite(vignette(W, H, 85))
    sky = grain(sky)
    sky.convert("RGB").resize((1000, 1250), Image.LANCZOS).save(
        f"{OUT}/coach.jpg", quality=88)
    print("coach.jpg OK")


# ---------- 3. OG: ảnh chia sẻ mạng xã hội ----------
def tracked_text(d, xy, text, font, fill, tracking):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill)
        x += d.textlength(ch, font=font) + tracking


def make_og():
    W, H = 1200 * SS, 630 * SS
    sky = vgrad(W, H, [
        (0.00, (10, 16, 13)),
        (0.40, (22, 36, 26)),
        (0.62, (74, 74, 42)),
        (0.80, (168, 122, 62)),
        (1.00, (222, 172, 90)),
    ]).convert("RGBA")

    sun_cx, sun_cy = W * 0.74, H * 0.52
    paste_glow(sky, glow(int(W * 0.85), (242, 206, 138), 120), sun_cx, sun_cy)

    sky.alpha_composite(ridge(W, H, H * 0.66, H * 0.05, (23, 38, 29), 1.9))
    sky.alpha_composite(mist(W, H, H * 0.69, H * 0.09, 26))

    sun_r = W * 0.085
    sun = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sun).ellipse(
        [sun_cx - sun_r, sun_cy - sun_r, sun_cx + sun_r, sun_cy + sun_r],
        fill=(242, 206, 138, 235))
    sky.alpha_composite(sun.filter(ImageFilter.GaussianBlur(3 * SS)))

    sky.alpha_composite(ridge(W, H, H * 0.78, H * 0.045, (13, 22, 16), 3.7))

    fig, ground = meditator(int(H * 0.34), (8, 14, 10))
    px = int(W * 0.74 - fig.width / 2)
    py = int(H * 0.86 - ground)
    sky.alpha_composite(fig, (px, py))

    # phủ tối bên trái cho chữ
    gmask = Image.linear_gradient("L").rotate(90, expand=True).resize((W, H))
    gmask = gmask.point(lambda v: int((255 - v) * 0.72))
    dark = Image.new("RGBA", (W, H), (8, 13, 10, 255))
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shade.paste(dark, (0, 0), gmask)
    sky.alpha_composite(shade)

    d = ImageDraw.Draw(sky)
    georgia_i = ImageFont.truetype(
        "/System/Library/Fonts/Supplemental/Georgia Italic.ttf", 118 * SS)
    arial_u = ImageFont.truetype(
        "/System/Library/Fonts/Supplemental/Arial Unicode.ttf", 34 * SS)
    arial_s = ImageFont.truetype(
        "/System/Library/Fonts/Supplemental/Arial Unicode.ttf", 21 * SS)

    x0 = 84 * SS
    tracked_text(d, (x0, 130 * SS), "TẬP YOGA TẠI NHÀ", arial_s,
                 (169, 199, 163, 255), 9 * SS)
    d.text((x0 - 6 * SS, 175 * SS), "Hà An Yoga", font=georgia_i,
           fill=(238, 244, 238, 255))
    d.text((x0, 360 * SS), "Tập đúng, tập đủ, tập đều —", font=arial_u,
           fill=(200, 214, 202, 255))
    d.text((x0, 408 * SS), "lộ trình 90 ngày, 20 phút mỗi ngày.", font=arial_u,
           fill=(200, 214, 202, 255))
    # gạch nhấn màu hổ phách
    d.rounded_rectangle([x0, 490 * SS, x0 + 132 * SS, 498 * SS],
                        radius=4 * SS, fill=(228, 178, 93, 255))

    sky.alpha_composite(vignette(W, H, 80))
    sky = grain(sky)
    sky.convert("RGB").resize((1200, 630), Image.LANCZOS).save(
        f"{OUT}/og.jpg", quality=86)
    print("og.jpg OK")


make_hero()
make_coach()
make_og()
