from pathlib import Path


PILLS = [
    (
        "btn-portfolio.svg",
        "Portfolio",
        '<path d="M19 20.5 L26 14.5 L33 20.5 M21 19.5 V26 H31 V19.5" fill="none" stroke="#f5c542" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>',
    ),
    (
        "btn-linkedin.svg",
        "LinkedIn",
        '<rect x="18" y="12" width="16" height="16" rx="3.5" fill="#0a66c2"/><text x="26" y="23.5" text-anchor="middle" class="sans" font-size="10.5" font-weight="800" fill="#ffffff">in</text>',
    ),
    (
        "btn-unstop.svg",
        "Unstop",
        '<circle cx="26" cy="20" r="8" fill="#f5c542"/><text x="26" y="23.2" text-anchor="middle" class="sans" font-size="9" font-weight="800" fill="#120a24">US</text>',
    ),
    (
        "btn-internshala.svg",
        "Internshala",
        '<rect x="18" y="12" width="16" height="16" rx="3.5" fill="#00a5ec"/><path d="M21 20 L31 15 L28 25 L25.5 21.5 Z" fill="#ffffff"/>',
    ),
    (
        "btn-contact.svg",
        "Contact",
        '<rect x="18" y="14" width="16" height="12" rx="2" fill="none" stroke="#f5c542" stroke-width="1.5"/><path d="M18.8 15 L26 20.8 L33.2 15" fill="none" stroke="#f5c542" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>',
    ),
]


SVG_TEMPLATE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 162 40" width="162" height="40" role="img" aria-label="__LABEL__">
  <defs>
    <linearGradient id="pillBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#1b1136"/>
      <stop offset="100%" stop-color="#110922"/>
    </linearGradient>
    <linearGradient id="pillBorder" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f5c542"/>
      <stop offset="55%" stop-color="#9e7220"/>
      <stop offset="100%" stop-color="#7c4dff"/>
    </linearGradient>
    <style>
      .sans { font-family: 'Segoe UI', Roboto, Ubuntu, Cantarell, Arial, sans-serif; }
    </style>
  </defs>

  <rect x="1.5" y="1.5" width="159" height="37" rx="18.5" fill="url(#pillBg)" stroke="url(#pillBorder)" stroke-width="1.4"/>

  __ICON__

  <text x="84" y="24.5" text-anchor="middle" class="sans" font-size="13.5" font-weight="600" fill="#f3edf9">__LABEL__</text>

  <path d="M137 23 L144 16 M139 16 L144 16 L144 21" fill="none" stroke="#f5c542" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
"""


def main() -> None:
    output_dir = Path("assets")
    output_dir.mkdir(parents=True, exist_ok=True)
    for filename, label, icon in PILLS:
        svg = (
            SVG_TEMPLATE.replace("__LABEL__", label)
            .replace("__ICON__", icon)
        )
        (output_dir / filename).write_text(svg, encoding="utf-8")
    print(f"Generated {len(PILLS)} link pill SVGs.")


if __name__ == "__main__":
    main()
    
