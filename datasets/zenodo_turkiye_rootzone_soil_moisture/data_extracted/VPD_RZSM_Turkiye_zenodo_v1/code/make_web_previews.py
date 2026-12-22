r"""Web preview copies of the figure PNGs: ~900 px wide JPEG on white, quality 80 (lowered stepwise only if > 60 KB).
Originals are not modified. Usage: py scripts\make_web_previews.py <project_root>
"""
import sys
from pathlib import Path
from PIL import Image

F = Path(sys.argv[1]) / "results" / "figures"; out = F / "web"; out.mkdir(exist_ok=True)
for p in sorted(F.glob("fig*.png")):
    im = Image.open(p)
    bg = Image.new("RGB", im.size, "white")
    bg.paste(im, mask=im.split()[-1] if im.mode in ("RGBA", "LA") else None)
    w = 900; h = round(bg.height * w / bg.width)
    sm = bg.resize((w, h), Image.LANCZOS)
    dst = out / f"{p.stem}_web.jpg"
    for q in (80, 75, 70, 65, 60):
        sm.save(dst, "JPEG", quality=q, optimize=True, progressive=True)
        if dst.stat().st_size <= 60 * 1024:
            break
    print(f"{dst.name}\t{w}x{h}\tq={q}\t{dst.stat().st_size} bytes")
