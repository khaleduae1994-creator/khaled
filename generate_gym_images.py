#!/usr/bin/env python3
"""Generate realistic-looking gym images using Pillow."""

from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import math
import random
import os

output_dir = "/vercel/sandbox/gym_images"
os.makedirs(output_dir, exist_ok=True)

random.seed(42)

W, H = 1200, 800

# ──────────────────────────────────────────────
# HELPERS
# ──────────────────────────────────────────────

def gradient_fill(draw, x0, y0, x1, y1, color_top, color_bottom, steps=200):
    """Vertical gradient rectangle."""
    height = y1 - y0
    for i in range(steps):
        t = i / steps
        r = int(color_top[0] + (color_bottom[0] - color_top[0]) * t)
        g = int(color_top[1] + (color_bottom[1] - color_top[1]) * t)
        b = int(color_top[2] + (color_bottom[2] - color_top[2]) * t)
        y = y0 + int(height * i / steps)
        draw.rectangle([x0, y, x1, y + max(1, height // steps)], fill=(r, g, b))

def lighten(color, amount=40):
    return tuple(min(255, c + amount) for c in color)

def darken(color, amount=40):
    return tuple(max(0, c - amount) for c in color)

def add_noise(img, intensity=8):
    import random as _r
    pixels = img.load()
    for y in range(img.height):
        for x in range(img.width):
            px = pixels[x, y]
            n = _r.randint(-intensity, intensity)
            pixels[x, y] = tuple(max(0, min(255, c + n)) for c in px[:3])
    return img

def draw_perspective_floor(draw, color_near, color_far, y_horizon, bottom):
    """Tiled floor with perspective."""
    tile_rows = 14
    for row in range(tile_rows):
        t = row / tile_rows
        y_top = int(y_horizon + (bottom - y_horizon) * (t ** 1.6))
        y_bot = int(y_horizon + (bottom - y_horizon) * ((t + 1 / tile_rows) ** 1.6))
        r = int(color_far[0] + (color_near[0] - color_far[0]) * t)
        g = int(color_far[1] + (color_near[1] - color_far[1]) * t)
        b = int(color_far[2] + (color_near[2] - color_far[2]) * t)
        base = (r, g, b)
        shading = (max(0, r - 15), max(0, g - 15), max(0, b - 15)) if row % 2 == 0 else base
        draw.rectangle([0, y_top, W, y_bot], fill=shading)
        # tile lines
        cols = 8
        for col in range(1, cols):
            cx = W * col // cols
            draw.line([cx, y_top, cx, y_bot], fill=darken(shading, 20), width=1)

def draw_ceiling_lights(draw, count=5, y=60):
    """Recessed ceiling spotlights."""
    for i in range(count):
        cx = int(W * (i + 0.5) / count)
        # housing
        draw.ellipse([cx - 18, y - 6, cx + 18, y + 6], fill=(50, 50, 55))
        # glow
        for r in range(12, 0, -1):
            alpha_v = int(220 * (12 - r) / 12)
            draw.ellipse([cx - r, y - r // 2, cx + r, y + r // 2],
                         fill=(255, 245, 200, alpha_v))
        # beam
        beam_h = 200
        beam_w = 80
        for step in range(20):
            s = step / 20
            bx = int(beam_w * s / 2)
            by = int(beam_h * s)
            a = int(15 * (1 - s))
            draw.polygon([cx, y, cx - bx, y + by, cx + bx, y + by],
                         fill=(255, 245, 180, a))

# ──────────────────────────────────────────────
# IMAGE 1: GYM INTERIOR — WEIGHT ROOM
# ──────────────────────────────────────────────

def make_weight_room():
    img = Image.new("RGB", (W, H), (0, 0, 0))
    draw = ImageDraw.Draw(img, "RGBA")

    # Background walls
    gradient_fill(draw, 0, 0, W, H, (28, 28, 35), (18, 18, 22))

    # Ceiling
    draw.rectangle([0, 0, W, 80], fill=(22, 22, 28))

    # Back wall (slightly lighter)
    y_horizon = 300
    gradient_fill(draw, 0, 80, W, y_horizon, (38, 38, 50), (30, 30, 40))

    # Floor
    draw_perspective_floor(draw, (60, 55, 50), (38, 35, 32), y_horizon, H)

    # ── Mirror wall panels ──
    for i in range(4):
        mx = 20 + i * 295
        draw.rectangle([mx, 90, mx + 270, y_horizon - 10], fill=(45, 48, 55))
        draw.rectangle([mx + 3, 93, mx + 267, y_horizon - 13], fill=(50, 54, 62))
        # reflection tint
        for step in range(10):
            alpha = int(25 * (10 - step) / 10)
            draw.rectangle([mx + step * 3, 93, mx + 267, y_horizon - 13],
                           fill=(180, 200, 220, alpha))
        # mirror frame
        draw.rectangle([mx, 90, mx + 270, y_horizon - 10], outline=(70, 70, 80), width=2)

    # ── Ceiling lights ──
    draw_ceiling_lights(draw, 5, y=55)

    # ── Dumbbell rack (right side) ──
    rack_x, rack_y = 820, 280
    # Rack frame
    draw.rectangle([rack_x, rack_y, rack_x + 320, rack_y + 200], fill=(35, 35, 40))
    draw.rectangle([rack_x + 5, rack_y + 5, rack_x + 315, rack_y + 195], fill=(40, 40, 48))
    # Shelves
    for shelf in range(3):
        sy = rack_y + 30 + shelf * 58
        draw.rectangle([rack_x + 5, sy, rack_x + 315, sy + 8], fill=(60, 60, 70))
        # Dumbbells on shelf
        dumbbell_colors = [(90, 90, 95), (180, 40, 40), (40, 100, 180), (50, 150, 80), (220, 160, 30)]
        for d in range(5):
            dc = dumbbell_colors[d % len(dumbbell_colors)]
            dx = rack_x + 20 + d * 58
            dy = sy - 22
            # Handle
            draw.rectangle([dx + 10, dy + 8, dx + 40, dy + 14], fill=darken(dc, 30))
            # Left plate
            draw.ellipse([dx, dy, dx + 20, dy + 22], fill=dc)
            draw.ellipse([dx + 3, dy + 3, dx + 17, dy + 19], fill=lighten(dc, 20))
            # Right plate
            draw.ellipse([dx + 30, dy, dx + 50, dy + 22], fill=dc)
            draw.ellipse([dx + 33, dy + 3, dx + 47, dy + 19], fill=lighten(dc, 20))

    # ── Barbells / plates on floor ──
    for i in range(3):
        bx = 100 + i * 180
        by = y_horizon + 30 + i * 20
        # Bar
        draw.rectangle([bx, by + 10, bx + 140, by + 14], fill=(160, 160, 170))
        # Plates
        plate_colors = [(30, 30, 35), (200, 40, 40), (40, 80, 200)]
        pc = plate_colors[i]
        for side, px_off in [(0, bx - 18), (1, bx + 130)]:
            draw.ellipse([px_off, by, px_off + 28, by + 24], fill=pc)
            draw.ellipse([px_off + 4, by + 4, px_off + 24, by + 20], fill=lighten(pc, 25))

    # ── Bench press station ──
    bench_x, bench_y = 200, 370
    # Uprights
    draw.rectangle([bench_x + 30, bench_y - 80, bench_x + 40, bench_y + 20], fill=(70, 70, 80))
    draw.rectangle([bench_x + 100, bench_y - 80, bench_x + 110, bench_y + 20], fill=(70, 70, 80))
    # Bar across
    draw.rectangle([bench_x - 20, bench_y - 78, bench_x + 160, bench_y - 72], fill=(150, 150, 160))
    # Plates on bar
    for px_off in [bench_x - 45, bench_x - 20, bench_x + 130, bench_x + 155]:
        draw.ellipse([px_off, bench_y - 92, px_off + 22, bench_y - 58], fill=(30, 30, 35))
        draw.ellipse([px_off + 3, bench_y - 89, px_off + 19, bench_y - 61], fill=(50, 50, 60))
    # Bench pad
    draw.rectangle([bench_x + 10, bench_y, bench_x + 130, bench_y + 18], fill=(30, 30, 35))
    draw.rectangle([bench_x + 10, bench_y, bench_x + 130, bench_y + 14], fill=(45, 42, 38))
    # Bench legs
    for lx in [bench_x + 15, bench_x + 115]:
        draw.rectangle([lx, bench_y + 14, lx + 10, bench_y + 50], fill=(60, 60, 70))

    # ── Cable machine silhouette ──
    cm_x, cm_y = 560, 120
    draw.rectangle([cm_x, cm_y, cm_x + 60, cm_y + 260], fill=(38, 38, 48))
    draw.rectangle([cm_x + 5, cm_y + 5, cm_x + 55, cm_y + 255], fill=(42, 42, 52))
    # Weight stack
    for w in range(10):
        wy = cm_y + 20 + w * 22
        draw.rectangle([cm_x + 12, wy, cm_x + 48, wy + 18], fill=(50, 50, 60))
        draw.rectangle([cm_x + 14, wy + 2, cm_x + 46, wy + 8], fill=(65, 65, 75))
    # Pulley
    draw.ellipse([cm_x + 15, cm_y - 15, cm_x + 45, cm_y + 15], fill=(55, 55, 65))
    draw.ellipse([cm_x + 20, cm_y - 10, cm_x + 40, cm_y + 10], fill=(70, 70, 80))
    # Cable
    draw.line([cm_x + 30, cm_y, cm_x + 30, cm_y - 40], fill=(120, 120, 130), width=2)

    # ── Motivational text on wall ──
    try:
        font_large = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf", 36)
        font_small = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans.ttf", 18)
    except:
        font_large = ImageFont.load_default()
        font_small = font_large

    text = "NO PAIN. NO GAIN."
    draw.text((80, 100), text, fill=(80, 80, 95), font=font_large)
    draw.text((80, 145), "TRAIN HARD. STAY FOCUSED.", fill=(60, 60, 72), font=font_small)

    # ── Atmosphere: subtle vignette ──
    vignette = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vignette)
    for r in range(300, 0, -1):
        alpha = int(120 * (300 - r) / 300)
        vd.ellipse([W // 2 - r * 2, H // 2 - r, W // 2 + r * 2, H // 2 + r],
                   outline=(0, 0, 0, alpha))
    img = img.convert("RGBA")
    img = Image.alpha_composite(img, vignette)
    img = img.convert("RGB")

    img = img.filter(ImageFilter.GaussianBlur(radius=0.4))
    enhancer = ImageEnhance.Contrast(img)
    img = enhancer.enhance(1.15)
    return img


# ──────────────────────────────────────────────
# IMAGE 2: CARDIO ZONE
# ──────────────────────────────────────────────

def make_cardio_zone():
    img = Image.new("RGB", (W, H), (0, 0, 0))
    draw = ImageDraw.Draw(img, "RGBA")

    # Background
    gradient_fill(draw, 0, 0, W, H, (20, 25, 35), (12, 15, 22))
    draw.rectangle([0, 0, W, 70], fill=(18, 20, 28))

    y_horizon = 310

    # Back wall with windows
    gradient_fill(draw, 0, 70, W, y_horizon, (32, 36, 50), (25, 28, 40))

    # Windows — bright outside light
    for i in range(3):
        wx = 60 + i * 360
        draw.rectangle([wx, 90, wx + 280, y_horizon - 20], fill=(180, 200, 230))
        # Light rays
        for ray in range(8):
            rx = wx + 20 + ray * 32
            draw.polygon([rx, 90, rx + 15, 90, rx + 15 + 60, y_horizon - 20, rx + 60, y_horizon - 20],
                         fill=(220, 230, 250, 30))
        # Window frame
        draw.rectangle([wx, 90, wx + 280, y_horizon - 20], outline=(60, 65, 80), width=3)
        draw.line([wx + 140, 90, wx + 140, y_horizon - 20], fill=(60, 65, 80), width=2)
        draw.line([wx, 190, wx + 280, 190], fill=(60, 65, 80), width=2)

    # Floor
    draw_perspective_floor(draw, (55, 50, 45), (35, 32, 28), y_horizon, H)

    # Ceiling lights
    draw_ceiling_lights(draw, 6, y=50)

    # ── Treadmills ──
    tmill_colors = [(38, 42, 55), (42, 46, 60)]
    for i in range(5):
        tx = 30 + i * 225
        ty = y_horizon + 10
        scale = 0.75 + i * 0.01
        tw, th = int(200 * scale), int(120 * scale)

        # Base frame
        draw.rectangle([tx, ty, tx + tw, ty + th], fill=tmill_colors[i % 2])
        draw.rectangle([tx + 4, ty + 4, tx + tw - 4, ty + th - 4], fill=(45, 50, 65))

        # Running belt
        belt_y = ty + th - 35
        draw.rectangle([tx + 10, belt_y, tx + tw - 10, belt_y + 28],
                       fill=(25, 25, 30))
        for stripe in range(0, tw - 20, 12):
            draw.line([tx + 10 + stripe, belt_y + 2, tx + 10 + stripe, belt_y + 26],
                      fill=(35, 35, 42), width=1)

        # Console / screen
        console_y = ty + 10
        draw.rectangle([tx + tw // 4, console_y, tx + 3 * tw // 4, console_y + 45],
                       fill=(30, 30, 38))
        draw.rectangle([tx + tw // 4 + 4, console_y + 4, tx + 3 * tw // 4 - 4, console_y + 38],
                       fill=(0, 180, 120))
        # Speed readout
        try:
            f = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf", 14)
        except:
            f = ImageFont.load_default()
        spd = f"{8 + i * 1.5:.1f}"
        draw.text((tx + tw // 4 + 8, console_y + 12), f"{spd} km/h", fill=(220, 255, 220), font=f)

        # Handrails
        draw.rectangle([tx + 5, ty + 45, tx + 20, belt_y], fill=(55, 58, 70))
        draw.rectangle([tx + tw - 20, ty + 45, tx + tw - 5, belt_y], fill=(55, 58, 70))

    # ── Stationary bikes ──
    for i in range(3):
        bx = 80 + i * 360
        by = y_horizon + 160
        # Frame
        draw.polygon([(bx, by), (bx + 60, by - 80), (bx + 120, by - 60), (bx + 80, by)],
                     fill=(50, 55, 68))
        # Wheel
        draw.ellipse([bx - 10, by - 60, bx + 50, by + 20], fill=(35, 38, 48))
        draw.ellipse([bx, by - 50, bx + 40, by + 10], fill=(45, 48, 60))
        draw.ellipse([bx + 14, by - 35, bx + 26, by - 25], fill=(60, 65, 78))
        # Seat
        draw.rectangle([bx + 100, by - 80, bx + 140, by - 72], fill=(30, 30, 38))
        # Handlebars
        draw.line([bx + 50, by - 80, bx + 80, by - 100], fill=(70, 75, 90), width=4)
        draw.line([bx + 65, by - 100, bx + 95, by - 100], fill=(70, 75, 90), width=4)

    # Label
    try:
        font_large = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf", 40)
    except:
        font_large = ImageFont.load_default()
    draw.text((40, 95), "CARDIO ZONE", fill=(0, 200, 150, 180), font=font_large)

    # Vignette
    vignette = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vignette)
    for r in range(280, 0, -1):
        alpha = int(100 * (280 - r) / 280)
        vd.ellipse([W // 2 - r * 2, H // 2 - r, W // 2 + r * 2, H // 2 + r],
                   outline=(0, 0, 0, alpha))
    img = img.convert("RGBA")
    img = Image.alpha_composite(img, vignette)
    img = img.convert("RGB")

    enhancer = ImageEnhance.Contrast(img)
    img = enhancer.enhance(1.12)
    return img


# ──────────────────────────────────────────────
# IMAGE 3: OLYMPIC LIFTING PLATFORM
# ──────────────────────────────────────────────

def make_lifting_platform():
    img = Image.new("RGB", (W, H), (0, 0, 0))
    draw = ImageDraw.Draw(img, "RGBA")

    gradient_fill(draw, 0, 0, W, H, (22, 20, 18), (12, 11, 10))
    draw.rectangle([0, 0, W, 60], fill=(18, 17, 15))

    y_horizon = 290

    # Back wall — concrete texture
    for y in range(60, y_horizon):
        v = 35 + int(8 * math.sin(y * 0.3)) + random.randint(-3, 3)
        draw.line([0, y, W, y], fill=(v, v - 2, v - 4))

    # Floor — dark rubber
    draw_perspective_floor(draw, (42, 35, 30), (28, 22, 18), y_horizon, H)

    # Ceiling lights — industrial
    draw_ceiling_lights(draw, 4, y=45)

    # ── Platform (center) ──
    plat_x, plat_y = 300, y_horizon + 20
    plat_w, plat_h = 600, 20

    # Platform edge highlight
    draw.rectangle([plat_x - 5, plat_y - 4, plat_x + plat_w + 5, plat_y + plat_h + 4],
                   fill=(50, 40, 30))
    # Platform surface — wood grain
    for row in range(8):
        ry = plat_y + row * (plat_h // 8)
        grain_color = (110 + row * 4, 80 + row * 3, 50 + row * 2)
        draw.rectangle([plat_x, ry, plat_x + plat_w, ry + plat_h // 8], fill=grain_color)
    # Platform border stripes (red/blue)
    draw.rectangle([plat_x, plat_y, plat_x + 30, plat_y + plat_h], fill=(180, 30, 30))
    draw.rectangle([plat_x + 30, plat_y, plat_x + 60, plat_y + plat_h], fill=(30, 50, 180))
    draw.rectangle([plat_x + plat_w - 60, plat_y, plat_x + plat_w - 30, plat_y + plat_h], fill=(30, 50, 180))
    draw.rectangle([plat_x + plat_w - 30, plat_y, plat_x + plat_w, plat_y + plat_h], fill=(180, 30, 30))

    # ── Barbell on platform ──
    bar_y = plat_y - 10
    bar_len = 500
    bar_x = plat_x + (plat_w - bar_len) // 2
    # Bar
    draw.rectangle([bar_x, bar_y + 8, bar_x + bar_len, bar_y + 14], fill=(180, 180, 195))
    draw.rectangle([bar_x + 10, bar_y + 9, bar_x + bar_len - 10, bar_y + 13], fill=(210, 210, 220))

    # Big bumper plates
    plate_specs = [
        ((200, 40, 40), 52, 14),   # 25kg red — outermost
        ((30, 50, 180), 44, 12),   # 20kg blue
        ((240, 200, 30), 38, 10),  # 15kg yellow
        ((30, 140, 50), 32, 8),    # 10kg green
    ]
    for pc, plate_r, plate_w in plate_specs:
        for side_x in [bar_x + plate_w // 2, bar_x + bar_len - plate_w // 2]:
            draw.ellipse([side_x - plate_r, bar_y + 11 - plate_r,
                          side_x + plate_r, bar_y + 11 + plate_r], fill=pc)
            draw.ellipse([side_x - plate_r + 5, bar_y + 11 - plate_r + 5,
                          side_x + plate_r - 5, bar_y + 11 + plate_r - 5],
                         fill=lighten(pc, 30))
            # Center hole
            draw.ellipse([side_x - 8, bar_y + 3, side_x + 8, bar_y + 19], fill=(20, 20, 25))

    # ── Extra plates stacked on floor ──
    for stack in range(3):
        sx = 80 + stack * 150
        sy = y_horizon + 40
        stack_colors = [(200, 40, 40), (30, 50, 180), (240, 200, 30)]
        sc = stack_colors[stack]
        for plate_num in range(4):
            py = sy + plate_num * 18
            draw.ellipse([sx - 42, py, sx + 42, py + 85], fill=sc)
            draw.ellipse([sx - 36, py + 6, sx + 36, py + 73], fill=lighten(sc, 25))
            draw.ellipse([sx - 8, py + 30, sx + 8, py + 50], fill=(20, 20, 25))

    # ── Squat rack ──
    sqr_x = 850
    sqr_y = 120
    sqr_h = 220
    # Uprights
    for ux in [sqr_x, sqr_x + 120]:
        draw.rectangle([ux, sqr_y, ux + 18, sqr_y + sqr_h], fill=(50, 55, 65))
        # J-hooks
        for jy in [sqr_y + 60, sqr_y + 100]:
            draw.rectangle([ux + 18, jy, ux + 34, jy + 14], fill=(70, 75, 85))
    # Cross-bar at top
    draw.rectangle([sqr_x, sqr_y, sqr_x + 138, sqr_y + 12], fill=(60, 65, 75))
    draw.rectangle([sqr_x, sqr_y + sqr_h - 8, sqr_x + 138, sqr_y + sqr_h], fill=(60, 65, 75))
    # Bar on hooks
    draw.rectangle([sqr_x - 30, sqr_y + 62, sqr_x + 168, sqr_y + 68], fill=(160, 160, 175))
    # Plates on bar
    for px_off in [sqr_x - 60, sqr_x - 38, sqr_x + 150, sqr_x + 170]:
        draw.ellipse([px_off, sqr_y + 40, px_off + 28, sqr_y + 90], fill=(30, 30, 38))
        draw.ellipse([px_off + 4, sqr_y + 44, px_off + 24, sqr_y + 86], fill=(50, 50, 60))

    # Label
    try:
        font_large = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf", 38)
    except:
        font_large = ImageFont.load_default()
    draw.text((50, 80), "OLYMPIC LIFTING PLATFORM", fill=(200, 180, 80, 200), font=font_large)

    # Vignette
    vignette = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vignette)
    for r in range(320, 0, -1):
        alpha = int(140 * (320 - r) / 320)
        vd.ellipse([W // 2 - r * 2, H // 2 - r, W // 2 + r * 2, H // 2 + r],
                   outline=(0, 0, 0, alpha))
    img = img.convert("RGBA")
    img = Image.alpha_composite(img, vignette)
    img = img.convert("RGB")

    enhancer = ImageEnhance.Contrast(img)
    img = enhancer.enhance(1.2)
    return img


# ──────────────────────────────────────────────
# IMAGE 4: FUNCTIONAL TRAINING AREA
# ──────────────────────────────────────────────

def make_functional_area():
    img = Image.new("RGB", (W, H), (0, 0, 0))
    draw = ImageDraw.Draw(img, "RGBA")

    gradient_fill(draw, 0, 0, W, H, (18, 22, 30), (10, 13, 18))
    draw.rectangle([0, 0, W, 65], fill=(15, 18, 24))

    y_horizon = 300

    # Back wall — darker
    gradient_fill(draw, 0, 65, W, y_horizon, (28, 32, 44), (22, 26, 36))

    # Floor — rubber mat (green/black)
    for y in range(y_horizon, H):
        t = (y - y_horizon) / (H - y_horizon)
        r = int(30 + 15 * t)
        g = int(45 + 20 * t)
        b = int(30 + 10 * t)
        draw.line([0, y, W, y], fill=(r, g, b))

    # Rubber mat tiles
    for row in range(10):
        ry = y_horizon + row * ((H - y_horizon) // 10)
        draw.line([0, ry, W, ry], fill=(25, 35, 25), width=2)
    for col in range(8):
        draw.line([col * (W // 8), y_horizon, col * (W // 8), H], fill=(25, 35, 25), width=2)

    # Ceiling lights
    draw_ceiling_lights(draw, 5, y=50)

    # ── Rig / pull-up bars ──
    rig_x, rig_y = 100, 80
    rig_w, rig_h = 900, 200

    # Vertical uprights
    for i in range(5):
        ux = rig_x + i * (rig_w // 4)
        draw.rectangle([ux - 8, rig_y, ux + 8, rig_y + rig_h + 50], fill=(55, 60, 72))
        draw.rectangle([ux - 5, rig_y + 2, ux + 5, rig_y + rig_h + 48], fill=(70, 75, 88))

    # Top bars
    for row in range(3):
        by = rig_y + row * 65
        draw.rectangle([rig_x, by, rig_x + rig_w, by + 10], fill=(60, 65, 78))

    # Pull-up bars (horizontal)
    for i in range(4):
        pbx = rig_x + 20 + i * (rig_w // 4)
        pby = rig_y + 12
        draw.rectangle([pbx, pby, pbx + 160, pby + 12], fill=(80, 85, 100))
        draw.rectangle([pbx + 5, pby + 2, pbx + 155, pby + 8], fill=(100, 105, 120))

    # ── Battle ropes on floor ──
    for r in range(2):
        rx = 150 + r * 700
        ry_start = y_horizon + 20
        amplitude = 18 + r * 5
        rope_color = (140, 90, 40) if r == 0 else (60, 100, 160)
        for thickness in range(5, 0, -1):
            prev_x, prev_y = rx, ry_start
            for seg in range(30):
                nx = rx + seg * 28
                ny = ry_start + int(amplitude * math.sin(seg * 0.6 + r))
                draw.line([prev_x, prev_y, nx, ny], fill=rope_color, width=thickness)
                prev_x, prev_y = nx, ny

    # ── Kettlebells on floor ──
    kb_colors = [(30, 30, 35), (180, 40, 40), (40, 90, 180), (50, 140, 60)]
    kb_weights = ["8kg", "16kg", "24kg", "32kg"]
    for i in range(4):
        kx = 80 + i * 260
        ky = y_horizon + 80
        kc = kb_colors[i]
        # Body
        draw.ellipse([kx, ky, kx + 70, ky + 70], fill=kc)
        draw.ellipse([kx + 5, ky + 5, kx + 65, ky + 65], fill=lighten(kc, 20))
        # Handle
        draw.arc([kx + 15, ky - 30, kx + 55, ky + 20], 180, 0, fill=kc, width=10)
        draw.arc([kx + 18, ky - 27, kx + 52, ky + 17], 180, 0, fill=lighten(kc, 30), width=6)
        # Label
        try:
            fk = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf", 14)
        except:
            fk = ImageFont.load_default()
        draw.text((kx + 15, ky + 25), kb_weights[i], fill=(220, 220, 220), font=fk)

    # ── Box jumps (plyo boxes) ──
    for b in range(3):
        bx = 450 + b * 230
        by = y_horizon + 30
        bh = 60 + b * 20
        box_col = (50, 55, 68)
        draw.rectangle([bx, by + (80 - bh), bx + 80, by + 80], fill=box_col)
        # Top face
        draw.polygon([(bx, by + (80 - bh)), (bx + 80, by + (80 - bh)),
                      (bx + 80, by + (80 - bh)), (bx, by + (80 - bh))],
                     fill=lighten(box_col, 20))
        # Height label
        try:
            fb = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf", 18)
        except:
            fb = ImageFont.load_default()
        draw.text((bx + 20, by + (80 - bh) + 10), f"{20 + b*10}cm", fill=(160, 160, 175), font=fb)

    # Label
    try:
        font_large = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf", 38)
    except:
        font_large = ImageFont.load_default()
    draw.text((50, 85), "FUNCTIONAL TRAINING", fill=(50, 200, 100, 200), font=font_large)

    # Vignette
    vignette = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vignette)
    for r in range(300, 0, -1):
        alpha = int(110 * (300 - r) / 300)
        vd.ellipse([W // 2 - r * 2, H // 2 - r, W // 2 + r * 2, H // 2 + r],
                   outline=(0, 0, 0, alpha))
    img = img.convert("RGBA")
    img = Image.alpha_composite(img, vignette)
    img = img.convert("RGB")

    enhancer = ImageEnhance.Contrast(img)
    img = enhancer.enhance(1.15)
    return img


# ──────────────────────────────────────────────
# IMAGE 5: GYM ENTRANCE / LOBBY
# ──────────────────────────────────────────────

def make_gym_lobby():
    img = Image.new("RGB", (W, H), (0, 0, 0))
    draw = ImageDraw.Draw(img, "RGBA")

    gradient_fill(draw, 0, 0, W, H, (25, 22, 30), (15, 12, 20))
    draw.rectangle([0, 0, W, 70], fill=(20, 18, 25))

    y_horizon = 280

    # Back wall — premium look
    gradient_fill(draw, 0, 70, W, y_horizon, (40, 36, 50), (30, 26, 38))

    # Floor — polished marble-like
    for y in range(y_horizon, H):
        t = (y - y_horizon) / (H - y_horizon)
        v = int(55 + 30 * t)
        draw.line([0, y, W, y], fill=(v, v - 2, v + 4))

    # Marble grid lines
    for row in range(8):
        ry = y_horizon + row * ((H - y_horizon) // 8)
        draw.line([0, ry, W, ry], fill=(60, 58, 68), width=2)
    for col in range(6):
        draw.line([col * (W // 6), y_horizon, col * (W // 6), H], fill=(60, 58, 68), width=2)

    # ── Logo wall (feature wall) ──
    fw_x, fw_y = 350, 80
    fw_w, fw_h = 500, 180
    # Wall panel
    draw.rectangle([fw_x, fw_y, fw_x + fw_w, fw_y + fw_h], fill=(30, 28, 38))
    draw.rectangle([fw_x + 5, fw_y + 5, fw_x + fw_w - 5, fw_y + fw_h - 5], fill=(35, 32, 44))
    # Accent strip
    draw.rectangle([fw_x, fw_y, fw_x + fw_w, fw_y + 6], fill=(200, 160, 80))
    draw.rectangle([fw_x, fw_y + fw_h - 6, fw_x + fw_w, fw_y + fw_h], fill=(200, 160, 80))

    try:
        font_logo = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf", 72)
        font_tagline = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans.ttf", 20)
        font_sub = ImageFont.truetype("/usr/share/fonts/dejavu/DejaVuSans.ttf", 16)
    except:
        font_logo = ImageFont.load_default()
        font_tagline = font_logo
        font_sub = font_logo

    draw.text((fw_x + 50, fw_y + 30), "IRONCORE", fill=(200, 160, 80), font=font_logo)
    draw.text((fw_x + 100, fw_y + 120), "FITNESS & PERFORMANCE", fill=(160, 150, 170), font=font_tagline)
    draw.text((fw_x + 165, fw_y + 148), "EST. 2019 · DUBAI, UAE", fill=(100, 95, 110), font=font_sub)

    # ── Reception desk ──
    desk_x, desk_y = 400, y_horizon + 30
    desk_w, desk_h = 400, 90
    # Desk front
    draw.rectangle([desk_x, desk_y, desk_x + desk_w, desk_y + desk_h], fill=(35, 30, 45))
    draw.rectangle([desk_x + 5, desk_y + 5, desk_x + desk_w - 5, desk_y + desk_h - 5], fill=(42, 37, 54))
    # Desk top
    draw.rectangle([desk_x - 10, desk_y - 8, desk_x + desk_w + 10, desk_y + 8], fill=(50, 44, 62))
    # Gold accent strip
    draw.rectangle([desk_x, desk_y + desk_h - 6, desk_x + desk_w, desk_y + desk_h], fill=(180, 140, 60))
    # Monitor on desk
    draw.rectangle([desk_x + 160, desk_y - 50, desk_x + 260, desk_y - 5], fill=(25, 22, 32))
    draw.rectangle([desk_x + 163, desk_y - 47, desk_x + 257, desk_y - 8], fill=(0, 150, 200))
    draw.rectangle([desk_x + 200, desk_y - 5, desk_x + 220, desk_y + 5], fill=(30, 28, 40))

    # ── Pillars ──
    for px in [120, 1080]:
        draw.rectangle([px - 25, y_horizon - 10, px + 25, H], fill=(42, 38, 52))
        draw.rectangle([px - 22, y_horizon - 7, px + 22, H], fill=(48, 44, 58))
        # Gold cap
        draw.rectangle([px - 30, y_horizon - 20, px + 30, y_horizon - 10], fill=(190, 150, 65))

    # ── Hanging pendant lights ──
    for lx in [200, 400, 600, 800, 1000]:
        # Wire
        draw.line([lx, 0, lx, 90], fill=(60, 58, 68), width=2)
        # Globe
        draw.ellipse([lx - 20, 90, lx + 20, 130], fill=(40, 38, 48))
        draw.ellipse([lx - 17, 93, lx + 17, 127], fill=(220, 200, 150))
        # Glow
        for r in range(40, 0, -2):
            a = int(8 * (40 - r) / 40)
            draw.ellipse([lx - r, 110 - r, lx + r, 110 + r], fill=(255, 240, 180, a))

    # ── Potted plants ──
    for px_plant in [60, 1130]:
        # Pot
        draw.polygon([(px_plant - 25, H - 20), (px_plant + 25, H - 20),
                      (px_plant + 20, H - 80), (px_plant - 20, H - 80)],
                     fill=(60, 50, 40))
        # Plant stems/leaves
        for leaf in range(6):
            angle = leaf * 60 * math.pi / 180
            lx2 = px_plant + int(40 * math.cos(angle))
            ly2 = H - 80 + int(-50 * abs(math.sin(angle)))
            draw.line([px_plant, H - 85, lx2, ly2], fill=(40, 100, 50), width=3)
            draw.ellipse([lx2 - 12, ly2 - 8, lx2 + 12, ly2 + 8], fill=(50, 130, 60))

    # Ceiling
    draw.rectangle([0, 0, W, 70], fill=(20, 18, 28))
    draw_ceiling_lights(draw, 6, y=55)

    # Vignette
    vignette = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vignette)
    for r in range(300, 0, -1):
        alpha = int(100 * (300 - r) / 300)
        vd.ellipse([W // 2 - r * 2, H // 2 - r, W // 2 + r * 2, H // 2 + r],
                   outline=(0, 0, 0, alpha))
    img = img.convert("RGBA")
    img = Image.alpha_composite(img, vignette)
    img = img.convert("RGB")

    enhancer = ImageEnhance.Contrast(img)
    img = enhancer.enhance(1.18)
    return img


# ──────────────────────────────────────────────
# MAIN
# ──────────────────────────────────────────────

images = [
    ("01_weight_room.jpg",       make_weight_room,      "Weight Room"),
    ("02_cardio_zone.jpg",       make_cardio_zone,      "Cardio Zone"),
    ("03_lifting_platform.jpg",  make_lifting_platform, "Olympic Lifting Platform"),
    ("04_functional_area.jpg",   make_functional_area,  "Functional Training Area"),
    ("05_gym_lobby.jpg",         make_gym_lobby,        "Gym Entrance / Lobby"),
]

print(f"Generating {len(images)} gym images...")
for filename, fn, label in images:
    print(f"  • {label} ...", end=" ", flush=True)
    im = fn()
    path = os.path.join(output_dir, filename)
    im.save(path, "JPEG", quality=95)
    print(f"saved → {path}  ({im.size[0]}×{im.size[1]})")

print(f"\n✅ All images saved to: {output_dir}/")
