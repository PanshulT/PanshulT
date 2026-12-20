"""Generate themed project-card SVGs for the profile README."""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets"
W, H = 600, 250
MONO = "'JetBrains Mono','SFMono-Regular',Menlo,Consolas,'Liberation Mono',monospace"
SANS = "'Inter','Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"

ICONS = {
    # simple line icons, drawn in a 48x48 box
    "rover": '<rect x="6" y="14" width="36" height="14" rx="3"/><path d="M14 14v-6h12l4 6"/><circle cx="10" cy="34" r="5"/><circle cx="24" cy="34" r="5"/><circle cx="38" cy="34" r="5"/><path d="M34 8l6-4"/>',
    "cart": '<path d="M6 30V16l6-8h22l8 8v14z"/><path d="M12 8v8h26"/><circle cx="14" cy="32" r="5"/><circle cx="36" cy="32" r="5"/><path d="M2 42c10-6 34-6 44 0" stroke-dasharray="3 4"/>',
    "search": '<circle cx="20" cy="20" r="12"/><path d="M29 29l12 12"/><path d="M14 17h12M14 23h8"/>',
    "chart": '<path d="M6 42V6M6 42h36"/><path d="M10 36c6-18 14-24 30-28" /><circle cx="22" cy="21" r="3"/><path d="M12 34l26-22" stroke-dasharray="3 4"/>',
}

CARDS = [
    dict(file="card-kratos.svg", tag="01 · MARS ROVER · IRC 2026", accent="#f97316", icon="rover",
         title="Kratos Rover Autonomy",
         lines=["Autonomy stack for a six-wheeled Mars rover:",
                "RTAB-Map SLAM, dual-EKF + GPS localisation, Nav2,",
                "YOLO cone detection fused with ZED depth, FSM docking."],
         chips=["ROS 2", "Nav2", "RTAB-Map", "ZED 2i", "YOLO"]),
    dict(file="card-golfcart.svg", tag="02 · SELF-DRIVING CART", accent="#34d399", icon="cart",
         title="Autonomous Golf Cart",
         lines=["Vision-based autonomy on a real vehicle: YOLOv11",
                "road segmentation, segmentation→costmap, closed-loop",
                "lane centring with encoder feedback, UART drive-by-wire."],
         chips=["ROS 2", "YOLOv11", "RealSense", "CARLA", "FAST-LIO2"]),
    dict(file="card-incident.svg", tag="03 · RESEARCH INTERNSHIP", accent="#22d3ee", icon="search",
         title="Incident Similarity Engine",
         lines=["Hybrid retrieval over ~25k incident reports:",
                "multilingual embeddings + BM25 + sparse Gower rerank,",
                "explainable matches, English/Hindi, FastAPI service."],
         chips=["Python", "FastAPI", "Transformers", "BM25", "pytest"]),
    dict(file="card-portfolio.svg", tag="04 · QUANT FINANCE", accent="#a78bfa", icon="chart",
         title="Multi-Asset Portfolio Optimisation",
         lines=["Eight assets across equities, commodities, energy",
                "and crypto: efficient frontier, max-Sharpe and",
                "min-variance portfolios, robustness study."],
         chips=["Python", "SciPy", "pandas", "MPT", "Matplotlib"]),
]


def chip_row(chips, accent, y):
    out, x = [], 32
    for c in chips:
        w = 16 + 7.6 * len(c)
        out.append(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="26" rx="13" fill="{accent}" fill-opacity=".10" stroke="{accent}" stroke-opacity=".45"/>'
                   f'<text x="{x + w / 2:.0f}" y="{y + 17.5}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{accent}">{escape(c)}</text>')
        x += w + 8
    return "".join(out)


def card(c):
    a = c["accent"]
    desc = "".join(
        f'<text x="32" y="{120 + i * 23}" font-family="{SANS}" font-size="15" fill="#a3b1c6">{escape(line)}</text>'
        for i, line in enumerate(c["lines"]))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(c['title'])}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0f1624"/><stop offset="1" stop-color="#0b0f17"/></linearGradient>
    <radialGradient id="g" cx="100%" cy="0%" r="70%"><stop offset="0" stop-color="{a}" stop-opacity=".18"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#18202e"/></pattern>
  </defs>
  <rect width="{W}" height="{H}" rx="16" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" rx="16" fill="url(#grid)" opacity=".6"/>
  <rect width="{W}" height="{H}" rx="16" fill="url(#g)"/>
  <rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="none" stroke="#223049"/>
  <rect x="0" y="28" width="4" height="56" rx="2" fill="{a}"/>
  <text x="32" y="46" font-family="{MONO}" font-size="12" letter-spacing="1.5" fill="{a}">{escape(c['tag'])}</text>
  <text x="32" y="82" font-family="{SANS}" font-size="26" font-weight="700" fill="#f3f4f6">{escape(c['title'])}</text>
  <g transform="translate({W - 80} 26)" fill="none" stroke="{a}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" opacity=".9">{ICONS[c['icon']]}</g>
  {desc}
  {chip_row(c['chips'], a, 196)}
  <text x="{W - 32}" y="{H - 22}" text-anchor="end" font-family="{MONO}" font-size="12" fill="#64748b">view repo →</text>
</svg>
'''


for c in CARDS:
    (OUT / c["file"]).write_text(card(c))
    print("wrote", c["file"])
