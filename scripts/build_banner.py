#!/usr/bin/env python3
"""Generate assets/banner.png for the AIGIS GitHub README.

Follows docs/design-system.md color tokens:
- Deep Slate canvas (#0F172A -> #162235), no purple/pink gradients
- Brand Cyan (#20BEFF), Red-Team Cerebrus (#E11D48), Blue-Team Aegis (#10B981)
"""

import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_PATH = os.path.join(ROOT, "assets", "banner.png")

ORBITRON = "/usr/share/fonts/sddm-astronaut-theme/Orbitron Black.ttf"
MONO_BOLD = "/usr/share/fonts/TTF/JetBrainsMonoNLNerdFont-Bold.ttf"
MONO_REG = "/usr/share/fonts/TTF/JetBrainsMonoNLNerdFont-Regular.ttf"


def main():
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    W, H = 1200, 340
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))

    # Crisp scientific slate gradient (no purple/pink)
    bg = Image.new("RGBA", (W, H), (15, 23, 42, 255))
    bdraw = ImageDraw.Draw(bg)
    for y in range(H):
        t = y / (H - 1)
        r = int(15 + 7 * t)
        g = int(23 + 11 * t)
        b = int(42 + 13 * t)
        bdraw.line([(0, y), (W, y)], fill=(r, g, b, 255))

    # Subtle hairline grid (alpha-composited)
    grid = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gdraw = ImageDraw.Draw(grid)
    for gx in range(0, W, 32):
        gdraw.line([(gx, 0), (gx, H)], fill=(148, 163, 184, 18), width=1)
    for gy in range(0, H, 32):
        gdraw.line([(0, gy), (W, gy)], fill=(148, 163, 184, 18), width=1)
    bg = Image.alpha_composite(bg, grid)

    # Restrained scientific ambient accents (Cyan, Red-Team, Blue-Team)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow)
    for step in range(4):
        pad = step * 28
        a = 10 - step * 2
        glow_draw.ellipse((30 - pad, 10 - pad, 460 + pad, 300 + pad), fill=(32, 190, 255, a))
        glow_draw.ellipse((700 - pad, 30 - pad, 980 + pad, 310 + pad), fill=(225, 29, 72, max(a - 2, 2)))
        glow_draw.ellipse((910 - pad, 30 - pad, 1180 + pad, 310 + pad), fill=(16, 185, 129, max(a - 2, 2)))
    bg = Image.alpha_composite(bg, glow)

    # Rounded card mask
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rounded_rectangle((2, 2, W - 3, H - 3), radius=20, fill=255)
    im.paste(bg, (0, 0), mask)
    draw = ImageDraw.Draw(im)

    # Clean all-around hairline border (per design-system.md)
    draw.rounded_rectangle((2, 2, W - 3, H - 3), radius=20, outline=(51, 65, 85, 255), width=2)

    # Fonts
    f_title = ImageFont.truetype(ORBITRON, 62)
    f_sub = ImageFont.truetype(MONO_BOLD, 16)
    f_pill = ImageFont.truetype(MONO_BOLD, 13)
    f_small = ImageFont.truetype(MONO_REG, 12)
    f_card_hdr = ImageFont.truetype(MONO_BOLD, 13)
    f_badge = ImageFont.truetype(MONO_BOLD, 11)

    # Top pill tag
    pill_txt = "ADVERSARIAL PROVING GROUND // LOCAL POC"
    pill_w = int(draw.textlength(pill_txt, font=f_pill))
    draw.rounded_rectangle((56, 40, 56 + pill_w + 26, 68), radius=8, fill=(14, 34, 54, 240), outline=(32, 190, 255, 220), width=1)
    draw.text((69, 46), pill_txt, font=f_pill, fill=(32, 190, 255, 255))

    # Hero Title
    draw.text((59, 89), "AIGIS", font=f_title, fill=(32, 190, 255, 120))
    draw.text((56, 86), "AIGIS", font=f_title, fill=(248, 250, 252, 255))

    # Subtitle (2 clean lines)
    draw.text((56, 166), "Adversarial Intelligence for Generative Immunity & Security", font=f_sub, fill=(226, 232, 240, 255))
    draw.text((56, 192), "Multi-Agent Wargaming & Remediation Simulation for FinTech Business Logic", font=f_small, fill=(148, 163, 184, 255))

    # Feature chips
    chips = [
        ("5-Agent Swarm", (32, 190, 255, 220)),
        ("TOCTOU & BOLA", (225, 29, 72, 220)),
        ("1M Telemetry Events", (16, 185, 129, 220)),
    ]
    cx = 56
    for label, col in chips:
        tw = int(draw.textlength(label, font=f_small))
        draw.rounded_rectangle((cx, 232, cx + tw + 22, 260), radius=6, fill=(20, 31, 51, 240), outline=col, width=1)
        draw.text((cx + 11, 238), label, font=f_small, fill=(226, 232, 240, 255))
        cx += tw + 30

    # Bottom technical stack line
    draw.text((56, 282), "FastAPI Async  |  SQLite WAL  |  PostgreSQL Snapshots  |  Offline Heuristic", font=f_small, fill=(100, 116, 139, 255))

    # Right-side Adversarial Arena Proving Ground Card
    ax0, ay0, ax1, ay1 = 724, 38, 1154, 302
    draw.rounded_rectangle((ax0 + 5, ay0 + 5, ax1 + 5, ay1 + 5), radius=14, fill=(4, 8, 18, 170))
    draw.rounded_rectangle((ax0, ay0, ax1, ay1), radius=14, fill=(15, 23, 42, 248), outline=(51, 65, 85, 255), width=2)

    # Arena header
    draw.line([(ax0 + 2, ay0 + 34), (ax1 - 2, ay0 + 34)], fill=(38, 52, 74, 255), width=1)
    draw.ellipse((ax0 + 16, ay0 + 12, ax0 + 25, ay0 + 21), fill=(32, 190, 255, 255))
    draw.text((ax0 + 34, ay0 + 10), "WARGAME ARENA", font=f_card_hdr, fill=(241, 245, 249, 255))
    mode_txt = "MOCK TARGET"
    mode_w = int(draw.textlength(mode_txt, font=f_badge))
    draw.text((ax1 - 16 - mode_w, ay0 + 11), mode_txt, font=f_badge, fill=(148, 163, 184, 255))

    # Left inner card: RED CEREBRUS
    rx0, ry0, rx1, ry1 = ax0 + 16, ay0 + 48, ax0 + 206, ay0 + 206
    draw.rounded_rectangle((rx0, ry0, rx1, ry1), radius=10, fill=(32, 16, 28, 235), outline=(225, 29, 72, 210), width=1)
    draw.ellipse((rx0 + 12, ry0 + 13, rx0 + 20, ry0 + 21), fill=(225, 29, 72, 255))
    draw.text((rx0 + 28, ry0 + 10), "RED CEREBRUS", font=f_card_hdr, fill=(251, 113, 133, 255))
    draw.line([(rx0 + 10, ry0 + 32), (rx1 - 10, ry0 + 32)], fill=(96, 30, 50, 220), width=1)
    red_lines = [
        "> TOCTOU Race Burst",
        "> Shadow API Scan",
        "> BOLA / IDOR Probe",
        "> Negative Amount",
    ]
    for i, line in enumerate(red_lines):
        draw.text((rx0 + 12, ry0 + 42 + i * 20), line, font=f_small, fill=(241, 214, 222, 255))
    draw.rounded_rectangle((rx0 + 12, ry1 - 30, rx1 - 12, ry1 - 10), radius=5, fill=(76, 14, 32, 240), outline=(225, 29, 72, 190), width=1)
    draw.text((rx0 + 24, ry1 - 26), "UNPATCHED: 200 DUP", font=f_badge, fill=(253, 164, 175, 255))

    # Right inner card: BLUE AEGIS
    bx0, by0, bx1, by1 = ax0 + 224, ay0 + 48, ax1 - 16, ay0 + 206
    draw.rounded_rectangle((bx0, by0, bx1, by1), radius=10, fill=(12, 34, 32, 235), outline=(16, 185, 129, 210), width=1)
    draw.ellipse((bx0 + 12, by0 + 13, bx0 + 20, by0 + 21), fill=(16, 185, 129, 255))
    draw.text((bx0 + 28, by0 + 10), "BLUE AEGIS", font=f_card_hdr, fill=(52, 211, 153, 255))
    draw.line([(bx0 + 10, by0 + 32), (bx1 - 10, by0 + 32)], fill=(20, 83, 66, 220), width=1)
    blue_lines = [
        "> Sentinel dTPS/dt",
        "> Read-Only SQL RCA",
        "> Atomic SQL Patch",
        "> 3-Stage Canary Plan",
    ]
    for i, line in enumerate(blue_lines):
        draw.text((bx0 + 12, by0 + 42 + i * 20), line, font=f_small, fill=(209, 250, 229, 255))
    draw.rounded_rectangle((bx0 + 12, by1 - 30, bx1 - 12, by1 - 10), radius=5, fill=(6, 62, 46, 240), outline=(16, 185, 129, 190), width=1)
    draw.text((bx0 + 22, by1 - 26), "PATCHED: 409 BLOCK", font=f_badge, fill=(110, 231, 183, 255))

    # Bottom status strip inside arena card
    sx0, sy0, sx1, sy1 = ax0 + 16, ay0 + 218, ax1 - 16, ay1 - 14
    draw.rounded_rectangle((sx0, sy0, sx1, sy1), radius=8, fill=(22, 33, 54, 240), outline=(51, 65, 85, 220), width=1)
    strip_txt = "Seeded Replay  ·  4-Vector Classifier  ·  SecOps Copilot"
    strip_w = int(draw.textlength(strip_txt, font=f_badge))
    draw.text((sx0 + (sx1 - sx0 - strip_w) // 2, sy0 + 9), strip_txt, font=f_badge, fill=(186, 204, 226, 255))

    im.save(OUT_PATH)
    print(f"Saved banner {OUT_PATH} ({W}x{H})")


if __name__ == "__main__":
    main()
