from datetime import datetime, timezone
from pathlib import Path


ANALYTICS_HEADER_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 34" width="900" height="34" role="img" aria-label="GitHub Activity and Live Stats">
  <style>
    .mono { font-family: 'Cascadia Code', Consolas, 'Liberation Mono', Menlo, monospace; }
  </style>
  <text x="8" y="24" class="mono" font-size="16" font-weight="700">
    <tspan fill="#f5c542">0x04</tspan>
    <tspan fill="#7c4dff"> // </tspan>
    <tspan fill="#f3edf9">github activity &amp; live stats</tspan>
  </text>
</svg>
"""


def build_footer_svg(year: int) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 84" width="900" height="84" role="img" aria-label="Terminal Footer">
  <defs>
    <linearGradient id="ftBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0d081a"/>
      <stop offset="55%" stop-color="#170e2e"/>
      <stop offset="100%" stop-color="#0e091f"/>
    </linearGradient>
    <linearGradient id="ftBorder" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#7c4dff"/>
      <stop offset="50%" stop-color="#f5c542"/>
      <stop offset="100%" stop-color="#7c4dff"/>
    </linearGradient>
    <style>
      .mono {{ font-family: 'Cascadia Code', Consolas, 'Liberation Mono', Menlo, monospace; }}
      .sans {{ font-family: 'Segoe UI', Roboto, Ubuntu, Cantarell, Arial, sans-serif; }}
      .cursor {{ animation: blink 1.1s step-end infinite; }}
      @keyframes blink {{
        0%, 50% {{ opacity: 1; }}
        50.01%, 100% {{ opacity: 0; }}
      }}
      .pulse {{ animation: glow 2.4s ease-in-out infinite; }}
      @keyframes glow {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.35; }}
      }}
    </style>
  </defs>

  <rect x="6" y="8" width="888" height="68" rx="12" fill="url(#ftBg)" stroke="url(#ftBorder)" stroke-width="1.3"/>

  <!-- Left Terminal Exit Line -->
  <text x="26" y="36" class="mono" font-size="13">
    <tspan fill="#f5c542" font-weight="700">ayuVcoder@github</tspan><tspan fill="#9a87bd">:</tspan><tspan fill="#b388ff">~$</tspan><tspan fill="#f3edf9"> exit</tspan><tspan class="cursor" fill="#f5c542">_</tspan>
  </text>

  <text x="26" y="59" class="sans" font-size="11.5" fill="#9a87bd">System Status: Online &amp; Building  //  &#169; {year} Ayushman Verma</text>

  <!-- Right Minimal Signal Pulse -->
  <polyline
    points="672,42 698,42 708,30 718,54 728,24 738,52 748,42 778,42"
    fill="none"
    stroke="#f5c542"
    stroke-width="1.6"
    stroke-linecap="round"
    stroke-linejoin="round"
    stroke-opacity="0.85"
  />
  <circle cx="798" cy="42" r="3.5" fill="#4ade80" class="pulse"/>
  <text x="808" y="46" class="mono" font-size="10.5" fill="#c4b5e0" letter-spacing="0.8">ONLINE</text>
</svg>
"""


def main() -> None:
    output_dir = Path("assets")
    output_dir.mkdir(parents=True, exist_ok=True)
    year = datetime.now(timezone.utc).year
    (output_dir / "header-analytics.svg").write_text(ANALYTICS_HEADER_SVG, encoding="utf-8")
    (output_dir / "footer.svg").write_text(build_footer_svg(year), encoding="utf-8")
    print("Generated header-analytics.svg and footer.svg.")


if __name__ == "__main__":
    main()
  
