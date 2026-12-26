from pathlib import Path


ACTIVE_BADGES = [
    (
        28, 84, "HTML5",
        '<rect x="36" y="90" width="16" height="16" rx="3" fill="#e34f26"/>'
        '<text x="44" y="102" text-anchor="middle" class="sans" font-size="10" font-weight="800" fill="#ffffff">5</text>',
    ),
    (
        122, 74, "CSS3",
        '<rect x="130" y="90" width="16" height="16" rx="3" fill="#1572b6"/>'
        '<text x="138" y="102" text-anchor="middle" class="sans" font-size="10" font-weight="800" fill="#ffffff">3</text>',
    ),
    (
        206, 112, "JavaScript",
        '<rect x="214" y="90" width="16" height="16" rx="3" fill="#f7df1e"/>'
        '<text x="222" y="102" text-anchor="middle" class="sans" font-size="9.5" font-weight="800" fill="#120a24">JS</text>',
    ),
    (
        328, 64, "Git",
        '<polygon points="344,90 352,98 344,106 336,98" fill="#f05032"/>'
        '<circle cx="344" cy="98" r="2.2" fill="#ffffff"/>',
    ),
    (
        402, 90, "GitHub",
        '<circle cx="418" cy="98" r="8" fill="#ffffff"/>'
        '<circle cx="415.5" cy="97.5" r="1.4" fill="#120a24"/>'
        '<circle cx="420.5" cy="97.5" r="1.4" fill="#120a24"/>'
        '<path d="M415 102 Q418 104 421 102" fill="none" stroke="#120a24" stroke-width="1.3" stroke-linecap="round"/>',
    ),
    (
        502, 98, "VS Code",
        '<rect x="510" y="90" width="16" height="16" rx="3" fill="#007acc"/>'
        '<path d="M514 95 L521 101 M521 95 L514 101 M521 93.5 V102.5" stroke="#ffffff" stroke-width="1.6" stroke-linecap="round"/>',
    ),
    (
        610, 152, "Chrome DevTools",
        '<circle cx="626" cy="98" r="7.5" fill="none" stroke="#4ade80" stroke-width="2"/>'
        '<circle cx="626" cy="98" r="3.2" fill="#38bdf8"/>',
    ),
    (
        772, 100, "Terminal",
        '<rect x="780" y="90" width="16" height="16" rx="3" fill="#2d1f4d" stroke="#f5c542" stroke-width="1.1"/>'
        '<text x="788" y="101.5" text-anchor="middle" class="mono" font-size="9.5" font-weight="700" fill="#f5c542">&gt;_</text>',
    ),
]


UPCOMING_BADGES = [
    (
        28, 92, "Python",
        '<rect x="36" y="160" width="16" height="16" rx="3" fill="#3776ab"/>'
        '<circle cx="41.5" cy="165.5" r="2.2" fill="#ffd43b"/>'
        '<circle cx="46.5" cy="170.5" r="2.2" fill="#ffffff"/>',
    ),
    (
        130, 94, "MySQL",
        '<ellipse cx="146" cy="164" rx="7" ry="3" fill="#4479a1"/>'
        '<path d="M139 164 V172 C139 173.8 153 173.8 153 172 V164" fill="none" stroke="#4479a1" stroke-width="1.8"/>'
        '<path d="M139 168 C139 169.8 153 169.8 153 168" fill="none" stroke="#f5c542" stroke-width="1.2"/>',
    ),
    (
        234, 76, "SQL",
        '<rect x="242" y="160" width="16" height="16" rx="3" fill="#d49a2a"/>'
        '<text x="250" y="171" text-anchor="middle" class="mono" font-size="7.5" font-weight="800" fill="#120a24">DB</text>',
    ),
]


def render_badges(items: list, y: int, fill: str, stroke: str) -> str:
    parts = []
    for x, width, label, icon in items:
        parts.append(
            f'  <rect x="{x}" y="{y}" width="{width}" height="32" rx="7" fill="{fill}" stroke="{stroke}" stroke-width="1.1"/>\n'
            f'  {icon}\n'
            f'  <text x="{x + 31}" y="{y + 20.5}" class="sans" font-size="12.5" font-weight="600" fill="#f3edf9">{label}</text>'
        )
    return "\n".join(parts)


TOOLKIT_SVG = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 226" width="900" height="226" role="img" aria-label="Tech Toolkit">
  <defs>
    <linearGradient id="tkBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0d081a"/>
      <stop offset="55%" stop-color="#170e2e"/>
      <stop offset="100%" stop-color="#0e091f"/>
    </linearGradient>
    <linearGradient id="tkBorder" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f5c542"/>
      <stop offset="60%" stop-color="#9e7220"/>
      <stop offset="100%" stop-color="#7c4dff"/>
    </linearGradient>
    <pattern id="tkGrid" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M 28 0 L 0 0 0 28" fill="none" stroke="#3b2669" stroke-width="0.55" stroke-opacity="0.3"/>
    </pattern>
    <clipPath id="tkClip">
      <rect x="6" y="42" width="888" height="178" rx="12"/>
    </clipPath>
    <style>
      .mono {{ font-family: 'Cascadia Code', Consolas, 'Liberation Mono', Menlo, monospace; }}
      .sans {{ font-family: 'Segoe UI', Roboto, Ubuntu, Cantarell, Arial, sans-serif; }}
    </style>
  </defs>

  <!-- Section Heading -->
  <text x="8" y="25" class="mono" font-size="16" font-weight="700">
    <tspan fill="#f5c542">0x02</tspan>
    <tspan fill="#7c4dff"> // </tspan>
    <tspan fill="#f3edf9">tech toolkit</tspan>
  </text>

  <!-- Main Card -->
  <g clip-path="url(#tkClip)">
    <rect x="6" y="42" width="888" height="178" fill="url(#tkBg)"/>
    <rect x="6" y="42" width="888" height="178" fill="url(#tkGrid)"/>
  </g>
  <rect x="6" y="42" width="888" height="178" rx="12" fill="none" stroke="url(#tkBorder)" stroke-width="1.5"/>

  <!-- Active Row -->
  <text x="28" y="71" class="mono" font-size="11" font-weight="700" fill="#e6b94c" letter-spacing="1.2">ACTIVE</text>
{render_badges(ACTIVE_BADGES, 82, "#21143d", "#5a3d99")}

  <!-- Upcoming Row -->
  <text x="28" y="141" class="mono" font-size="11" font-weight="700" fill="#b388ff" letter-spacing="1.2">UPCOMING / LEARNING</text>
{render_badges(UPCOMING_BADGES, 152, "#1b1136", "#9e7220")}

  <!-- Subtle Footer Comment -->
  <text x="28" y="205" class="mono" font-size="11" fill="#8e7db5">/* active frontend toolkit &amp; upcoming backend roadmap */</text>
</svg>
"""


PROJECTS_HEADER_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 34" width="900" height="34" role="img" aria-label="Featured Builds">
  <style>
    .mono { font-family: 'Cascadia Code', Consolas, 'Liberation Mono', Menlo, monospace; }
  </style>
  <text x="8" y="24" class="mono" font-size="16" font-weight="700">
    <tspan fill="#f5c542">0x03</tspan>
    <tspan fill="#7c4dff"> // </tspan>
    <tspan fill="#f3edf9">featured builds</tspan>
  </text>
</svg>
"""


def main() -> None:
    output_dir = Path("assets")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "toolkit.svg").write_text(TOOLKIT_SVG, encoding="utf-8")
    (output_dir / "header-projects.svg").write_text(PROJECTS_HEADER_SVG, encoding="utf-8")
    print("Generated toolkit.svg and header-projects.svg.")


if __name__ == "__main__":
    main()
    
