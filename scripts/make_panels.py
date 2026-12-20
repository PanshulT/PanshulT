from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets"
MONO = "'JetBrains Mono','SFMono-Regular',Menlo,Consolas,'Liberation Mono',monospace"
SANS = "'Inter','Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"


def frame(w, h, body, label):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0f1624"/><stop offset="1" stop-color="#0b0f17"/></linearGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#18202e"/></pattern>
  </defs>
  <rect width="{w}" height="{h}" rx="16" fill="url(#bg)"/>
  <rect width="{w}" height="{h}" rx="16" fill="url(#grid)" opacity=".6"/>
  <rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="16" fill="none" stroke="#223049"/>
{body}
</svg>
'''


# ---------------- toolbox ----------------
GROUPS = [
    ("ROBOTICS", "#f97316", ["ROS 2", "Nav2", "RTAB-Map", "SLAM Toolbox", "FAST-LIO2", "robot_localization", "Gazebo", "CARLA"]),
    ("PERCEPTION & ML", "#22d3ee", ["YOLO det/seg", "OpenCV", "PyTorch", "sentence-transformers", "scikit-learn", "BM25 / IR"]),
    ("SENSORS", "#34d399", ["ZED 2i", "Intel RealSense", "Livox MID-360", "GPS / IMU", "Rotary encoders", "UART / serial"]),
    ("SOFTWARE & QUANT", "#a78bfa", ["Python", "C++", "FastAPI", "pandas / NumPy", "SciPy", "Git · Linux"]),
]


def toolbox():
    w, col_w = 1200, 285
    parts = []
    max_rows = 0
    for gi, (name, accent, items) in enumerate(GROUPS):
        x0 = 30 + gi * (col_w + 6)
        parts.append(f'<text x="{x0}" y="52" font-family="{MONO}" font-size="12.5" letter-spacing="2" fill="{accent}">{escape(name)}</text>')
        parts.append(f'<rect x="{x0}" y="62" width="36" height="3" rx="1.5" fill="{accent}"/>')
        x, y, row = x0, 84, 0
        for it in items:
            cw = 18 + 7.4 * len(it)
            if x + cw > x0 + col_w - 4:
                x, y, row = x0, y + 36, row + 1
            parts.append(f'<rect x="{x}" y="{y}" width="{cw:.0f}" height="26" rx="13" fill="{accent}" fill-opacity=".10" stroke="{accent}" stroke-opacity=".45"/>'
                         f'<text x="{x + cw / 2:.0f}" y="{y + 17.5}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="#e2e8f0">{escape(it)}</text>')
            x += cw + 8
        max_rows = max(max_rows, row)
    h = 84 + (max_rows + 1) * 36 + 22
    return frame(w, h, "\n".join(parts), "Toolbox: robotics, perception and ML, sensors, software and quant")


# ---------------- mission log (timeline) ----------------
EVENTS = [
    ("2024", "Started dual degree", "CS + Econ · BITS Pilani Goa", "#94a3b8"),
    ("AUG 2025", "Joined Project Kratos", "autonomous navigation team", "#f97316"),
    ("AUG 2025", "Peer mentor", "BITS peer mentorship program", "#94a3b8"),
    ("JAN 2026", "Autonomous golf cart", "with Prof. Neena Goveas", "#34d399"),
    ("2026", "IRC 2026 · 14th place", "International Rover Challenge", "#f97316"),
    ("MAY 2026", "Research intern", "Carnot Research · AI", "#22d3ee"),
]


def timeline():
    w, h = 1200, 200
    x0, x1, y = 125, 1075, 92
    step = (x1 - x0) / (len(EVENTS) - 1)
    parts = [
        f'<text x="30" y="40" font-family="{MONO}" font-size="12.5" letter-spacing="2" fill="#64748b">// MISSION LOG</text>',
        f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="#223049" stroke-width="2"/>',
        f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="url(#trail)" stroke-width="2" stroke-dasharray="8 10">'
        f'<animate attributeName="stroke-dashoffset" from="0" to="-36" dur="1.6s" repeatCount="indefinite"/></line>',
    ]
    for i, (when, title, sub, color) in enumerate(EVENTS):
        x = x0 + i * step
        parts.append(f'<circle cx="{x:.0f}" cy="{y}" r="11" fill="{color}" fill-opacity=".15"/>'
                     f'<circle cx="{x:.0f}" cy="{y}" r="5.5" fill="{color}"/>')
        parts.append(f'<text x="{x:.0f}" y="{y - 24}" text-anchor="middle" font-family="{MONO}" font-size="11.5" letter-spacing="1" fill="{color}">{escape(when)}</text>')
        parts.append(f'<text x="{x:.0f}" y="{y + 38}" text-anchor="middle" font-family="{SANS}" font-size="14.5" font-weight="600" fill="#e5e7eb">{escape(title)}</text>')
        parts.append(f'<text x="{x:.0f}" y="{y + 59}" text-anchor="middle" font-family="{SANS}" font-size="12.5" fill="#8b9ab0">{escape(sub)}</text>')
    # rover driving along the log
    parts.append(f'''<g><rect x="-10" y="-7" width="20" height="12" rx="3" fill="#0b0f17" stroke="#e5e7eb" stroke-width="1.6"/>
      <circle cx="-6" cy="7" r="2.6" fill="#e5e7eb"/><circle cx="0" cy="7" r="2.6" fill="#e5e7eb"/><circle cx="6" cy="7" r="2.6" fill="#e5e7eb"/>
      <animateTransform attributeName="transform" type="translate" values="{x0},{y - 11};{x1},{y - 11};{x1},{y - 11}" keyTimes="0;.85;1" dur="12s" repeatCount="indefinite"/></g>''')
    body = ('<defs><linearGradient id="trail" gradientUnits="userSpaceOnUse" x1="125" y1="0" x2="1075" y2="0"><stop offset="0" stop-color="#f97316"/>'
            '<stop offset="1" stop-color="#22d3ee"/></linearGradient></defs>\n' + "\n".join(parts))
    return frame(w, h, body, "Mission log: 2024 BITS Pilani, 2025 Project Kratos and peer mentor, 2026 golf cart, IRC 2026 14th place, Carnot Research internship")


# ---------------- footer ----------------
def footer():
    w, h = 1200, 70
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="End of transmission">
  <defs><linearGradient id="l" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{w}" y2="0"><stop offset="0" stop-color="#f97316" stop-opacity="0"/><stop offset=".5" stop-color="#22d3ee"/><stop offset="1" stop-color="#34d399" stop-opacity="0"/></linearGradient></defs>
  <line x1="0" y1="35" x2="{w}" y2="35" stroke="url(#l)" stroke-width="1.5"/>
  <rect x="{w / 2 - 140}" y="22" width="280" height="26" rx="13" fill="#0b0f17" stroke="#223049"/>
  <text x="{w / 2}" y="39.5" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="3" fill="#64748b">END OF TRANSMISSION<tspan fill="#22d3ee"> ▌<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.2s" repeatCount="indefinite"/></tspan></text>
</svg>
'''


(OUT / "toolbox.svg").write_text(toolbox())
(OUT / "timeline.svg").write_text(timeline())
(OUT / "footer.svg").write_text(footer())
print("ok")
