#!/usr/bin/env python3
"""Render demo/demo.png (terminal transcript) and docs/social-preview.png
(1280x640 GitHub social preview) from real captured output. Stdlib+Pillow."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def demo_png() -> None:
    lines = []
    for raw in (ROOT / "demo" / "TRANSCRIPT.md").read_text(encoding="utf-8").splitlines():
        if raw.startswith("```"):
            continue
        lines.append(raw[:98])
    lines = lines[:76]
    font = ImageFont.truetype(MONO, 16)
    lh = 23
    w, h = 1320, lh * len(lines) + 90
    img = Image.new("RGB", (w, h), (13, 17, 23))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, w, 44], fill=(22, 27, 34))
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([18 + i * 26, 14, 34 + i * 26, 30], fill=c)
    d.text((110, 12), "rustxng-for-ai-agents - demo (real output, demo/demo.sh)",
           font=ImageFont.truetype(MONO_B, 15), fill=(230, 237, 243))
    y = 58
    for line in lines:
        color = (63, 185, 80) if line.startswith("$") else (230, 237, 243)
        if line.startswith("#"):
            color = (88, 166, 255)
        d.text((18, y), line, font=font, fill=color)
        y += lh
    out = ROOT / "demo" / "demo.png"
    img.save(out)
    print("wrote", out, img.size)


def social_png() -> None:
    w, h = 1280, 640
    img = Image.new("RGB", (w, h), (10, 14, 24))
    d = ImageDraw.Draw(img)
    for y in range(h):  # vertical gradient
        t = y / h
        d.line([(0, y), (w, y)], fill=(int(10 + 6 * t), int(14 + 16 * t), int(24 + 30 * t)))
    accent = (64, 170, 255)
    d.text((80, 64), "RUSTXNG FOR AI AGENTS", font=ImageFont.truetype(SANS_B, 30), fill=accent)
    d.text((80, 120), "One local search engine\nfor every coding agent",
           font=ImageFont.truetype(SANS_B, 64), fill=(240, 246, 255), spacing=10)
    d.text((80, 292), "OpenCode - Cursor - Codex - Claude Code - VS Code Copilot - Cline\n"
                      "Gemini CLI - Windsurf - Zed - Continue - Junie",
           font=ImageFont.truetype(SANS, 27), fill=(180, 200, 225), spacing=8)
    pills = ["No API keys", "No daemon", "38 keyless engines", "MCP stdio + HTTP"]
    x = 80
    for p in pills:
        f = ImageFont.truetype(SANS_B, 22)
        tw = d.textlength(p, font=f)
        d.rounded_rectangle([x, 400, x + tw + 34, 446], radius=23, outline=accent, width=2)
        d.text((x + 17, 410), p, font=f, fill=(200, 225, 255))
        x += tw + 52
    d.text((80, 540), "github.com/Tayeb-Ali/rustxng-for-ai-agents",
           font=ImageFont.truetype(MONO_B, 26), fill=(130, 170, 220))
    d.text((80, 580), "Self-hosted metasearch MCP - github.com/RustXNG/RustXNG",
           font=ImageFont.truetype(SANS, 20), fill=(120, 140, 170))
    out = ROOT / "docs" / "social-preview.png"
    img.save(out)
    print("wrote", out, img.size)


if __name__ == "__main__":
    demo_png()
    social_png()
