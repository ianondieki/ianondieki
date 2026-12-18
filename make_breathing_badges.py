"""Turn badge PNGs into 'breathing' animated SVGs for a GitHub README.

Usage: put this script in the same folder as your badge PNGs and run:
    python make_breathing_badges.py
It creates <name>-breathe.svg for each badge PNG listed below.
(Optional: pip install pillow  -> shrinks images so the SVGs stay small.)
"""
import base64, io, os

BADGES = [  # (png file, animation delay in seconds)
    ("aws-agentic-ai-badge.png", 0.0),
    ("cloud_pract.png", 0.3),
    ("gen_ai.png", 0.6),
    ("machine_learn.png", 0.9),
    ("network.png", 1.2),
    ("security.png", 1.5),
    ("serverless.png", 1.8),
    ("solns.png", 2.1),
]

def png_b64(path):
    try:
        from PIL import Image
        im = Image.open(path).convert("RGBA")
        im.thumbnail((320, 320))
        buf = io.BytesIO()
        im.save(buf, "PNG", optimize=True)
        data = buf.getvalue()
    except ImportError:
        data = open(path, "rb").read()
    return base64.b64encode(data).decode()

TEMPLATE = """<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="200" height="200" viewBox="0 0 200 200" role="img" aria-label="{label}">
  <style>
    .b {{ transform-box: fill-box; transform-origin: center;
         animation: breathe 2.6s ease-in-out {delay}s infinite; }}
    @keyframes breathe {{
      0%   {{ transform: scale(1);    filter: drop-shadow(0 0 0 rgba(255,153,0,0)); }}
      50%  {{ transform: scale(1.08); filter: drop-shadow(0 0 10px rgba(255,153,0,.75)); }}
      100% {{ transform: scale(1);    filter: drop-shadow(0 0 0 rgba(255,153,0,0)); }}
    }}
  </style>
  <image class="b" x="10" y="10" width="180" height="180" preserveAspectRatio="xMidYMid meet" href="data:image/png;base64,{b64}" xlink:href="data:image/png;base64,{b64}"/>
</svg>
"""

if __name__ == "__main__":
    for png, delay in BADGES:
        if not os.path.exists(png):
            print("skip (not found):", png)
            continue
        name = os.path.splitext(png)[0]
        label = name.replace("_", " ").replace("-", " ")
        with open(f"{name}-breathe.svg", "w") as f:
            f.write(TEMPLATE.format(label=label, delay=delay, b64=png_b64(png)))
        print("created", f"{name}-breathe.svg")
