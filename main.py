#!/usr/bin/env python3
"""
Sum up 5 December 2026's world news in one image.
Entry for make.fun bounty news-image-20261205.
Generates a consistent 1024x1024 PNG to /output/entry.png.
No network, deterministic.
"""

import os
from PIL import Image, ImageDraw, ImageFont

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")
SIZE = 1024

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Create white canvas
    img = Image.new("RGB", (SIZE, SIZE), "#f8f5f0")
    draw = ImageDraw.Draw(img)

    # Try to load a font; fall back to default
    try:
        font_title = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 42)
        font_headline = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28)
        font_body = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
        font_small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
        font_mast = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 36)
    except Exception:
        font_title = ImageFont.load_default()
        font_headline = ImageFont.load_default()
        font_body = ImageFont.load_default()
        font_small = ImageFont.load_default()
        font_mast = ImageFont.load_default()

    # Masthead
    draw.rectangle([0, 0, SIZE, 90], fill="#1a1a2e")
    draw.text((30, 20), "WORLD NEWS", fill="#ffffff", font=font_mast)
    draw.text((700, 30), "SAT 5 DEC 2026", fill="#e94560", font=font_body)

    # Red accent line
    draw.rectangle([0, 90, SIZE, 96], fill="#e94560")

    # Lead story: Nidal Hasan execution
    y = 120
    draw.rectangle([40, y, 980, y + 220], outline="#1a1a2e", width=2)
    draw.text((55, y + 15), "LEAD", fill="#e94560", font=font_small)
    draw.text((55, y + 40), "US Military Executes Fort Hood\nShooter Nidal Hasan", fill="#1a1a2e", font=font_headline)
    draw.text((55, y + 130), "First US military execution in 65 years.\nFiring squad at Fort Hood, Texas, 1pm CT.\nSupreme Court refused last-minute stay.\nHasan killed 13 in 2009 shooting.", fill="#333333", font=font_body)

    # Story panels
    stories = [
        ("MIGRANTS", "23 Die Off Tunisia", "Boat sinks near Mahdia.\n15 rescued, searches continue.\n4 children among dead.\nMediterranean route remains deadly."),
        ("EUROPE", "Baltic States + France\nCounter Russia", "Accord signed against\nhybrid operations and\nforeign interference."),
        ("MIDDLE EAST", "Gaza Flooding &\nSaudi Missile", "UN raises alarm over\nsevere flooding in Gaza.\nSaudi intercepts cruise\nmissile over Riyadh."),
        ("ASIA", "N. Korea Submarine", "South Korea says DPRK\nnearing completion of\nfirst nuclear-powered\nsubmarine."),
    ]

    positions = [(40, 370), (520, 370), (40, 640), (520, 640)]
    for (tag, title, body), (x, y) in zip(stories, positions):
        draw.rectangle([x, y, x + 460, y + 240], outline="#cccccc", width=1, fill="#ffffff")
        draw.rectangle([x, y, x + 460, y + 30], fill="#1a1a2e")
        draw.text((x + 12, y + 5), tag, fill="#ffffff", font=font_small)
        draw.text((x + 12, y + 45), title, fill="#1a1a2e", font=font_headline)
        draw.text((x + 12, y + 140), body, fill="#444444", font=font_body)

    # Footer
    draw.rectangle([0, 950, SIZE, SIZE], fill="#1a1a2e")
    draw.text((30, 965), "One image of the world's news \u2022 make.fun bounty entry \u2022 @seyi-abdullahi", fill="#aaaaaa", font=font_small)

    # Save
    img.save(OUTPUT_PATH, "PNG", optimize=True)
    print(f"Wrote {OUTPUT_PATH} ({os.path.getsize(OUTPUT_PATH)} bytes)")

if __name__ == "__main__":
    main()
