from pathlib import Path


STATS_ROW_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 112" width="900" height="112" role="img" aria-label="Quick-Stat Status Cards">
  <defs>
    <linearGradient id="cardBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#170e2e"/>
      <stop offset="100%" stop-color="#0e091f"/>
    </linearGradient>
    <linearGradient id="cardBorder" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f5c542"/>
      <stop offset="55%" stop-color="#8f6722"/>
      <stop offset="100%" stop-color="#7c4dff"/>
    </linearGradient>
    <style>
      .mono { font-family: 'Cascadia Code', Consolas, 'Liberation Mono', Menlo, monospace; }
      .sans { font-family: 'Segoe UI', Roboto, Ubuntu, Cantarell, Arial, sans-serif; }
    </style>
  </defs>

  <!-- Card 01 -->
  <rect x="6" y="8" width="210" height="96" rx="12" fill="url(#cardBg)" stroke="url(#cardBorder)" stroke-width="1.3"/>
  <text x="22" y="34" class="mono" font-size="10.5" font-weight="700" fill="#e6b94c" letter-spacing="1.1">[01] ACADEMICS</text>
  <text x="22" y="61" class="sans" font-size="14" font-weight="700" fill="#f3edf9">MCA (Integrated)</text>
  <text x="22" y="82" class="sans" font-size="12.5" fill="#c4b5e0">@ Gurugram University</text>

  <!-- Card 02 -->
  <rect x="232" y="8" width="210" height="96" rx="12" fill="url(#cardBg)" stroke="url(#cardBorder)" stroke-width="1.3"/>
  <text x="248" y="34" class="mono" font-size="10.5" font-weight="700" fill="#e6b94c" letter-spacing="1.1">[02] FOCUS</text>
  <text x="248" y="61" class="sans" font-size="14" font-weight="700" fill="#f3edf9">Web Development</text>
  <text x="248" y="82" class="sans" font-size="12.5" fill="#c4b5e0">HTML, CSS &amp; JavaScript</text>

  <!-- Card 03 -->
  <rect x="458" y="8" width="210" height="96" rx="12" fill="url(#cardBg)" stroke="url(#cardBorder)" stroke-width="1.3"/>
  <text x="474" y="34" class="mono" font-size="10.5" font-weight="700" fill="#e6b94c" letter-spacing="1.1">[03] STATUS</text>
  <text x="474" y="61" class="sans" font-size="14" font-weight="700" fill="#f3edf9">Open to Internships</text>
  <text x="474" y="82" class="sans" font-size="12.5" fill="#c4b5e0">&amp; Web Dev Projects</text>

  <!-- Card 04 -->
  <rect x="684" y="8" width="210" height="96" rx="12" fill="url(#cardBg)" stroke="url(#cardBorder)" stroke-width="1.3"/>
  <text x="700" y="34" class="mono" font-size="10.5" font-weight="700" fill="#e6b94c" letter-spacing="1.1">[04] LOCATION</text>
  <text x="700" y="61" class="sans" font-size="14" font-weight="700" fill="#f3edf9">Gurugram, Haryana</text>
  <text x="700" y="82" class="sans" font-size="12.5" fill="#c4b5e0">India (IST · UTC+5:30)</text>
</svg>
"""


FOCUS_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 288" width="900" height="288" role="img" aria-label="Current Focus and What I am Building">
  <defs>
    <linearGradient id="termBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0d081a"/>
      <stop offset="55%" stop-color="#170e2e"/>
      <stop offset="100%" stop-color="#0e091f"/>
    </linearGradient>
    <linearGradient id="goldHeader" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#d49a2a"/>
      <stop offset="50%" stop-color="#f5c542"/>
      <stop offset="100%" stop-color="#c98e20"/>
    </linearGradient>
    <linearGradient id="termBorder" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f5c542"/>
      <stop offset="60%" stop-color="#9e7220"/>
      <stop offset="100%" stop-color="#7c4dff"/>
    </linearGradient>
    <pattern id="termGrid" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M 28 0 L 0 0 0 28" fill="none" stroke="#3b2669" stroke-width="0.55" stroke-opacity="0.3"/>
    </pattern>
    <clipPath id="termClip">
      <rect x="6" y="42" width="888" height="240" rx="12"/>
    </clipPath>
    <style>
      .mono { font-family: 'Cascadia Code', Consolas, 'Liberation Mono', Menlo, monospace; }
      .sans { font-family: 'Segoe UI', Roboto, Ubuntu, Cantarell, Arial, sans-serif; }
    </style>
  </defs>

  <!-- Section Heading -->
  <text x="8" y="25" class="mono" font-size="16" font-weight="700">
    <tspan fill="#f5c542">0x01</tspan>
    <tspan fill="#7c4dff"> // </tspan>
    <tspan fill="#f3edf9">current focus &amp; what i'm building</tspan>
  </text>

  <!-- Terminal Window -->
  <g clip-path="url(#termClip)">
    <rect x="6" y="42" width="888" height="240" fill="url(#termBg)"/>
    <rect x="6" y="76" width="888" height="206" fill="url(#termGrid)"/>

    <!-- Gold Header Bar (Zero Apple UI) -->
    <rect x="6" y="42" width="888" height="34" fill="url(#goldHeader)"/>
    <text x="24" y="64" class="mono" font-size="12.5" font-weight="700" fill="#120a24">&gt;_ terminal // focus.md</text>

    <!-- Minimal Flat Window Controls -->
    <g stroke="#120a24" stroke-width="1.5" stroke-linecap="round" fill="none">
      <line x1="818" y1="59" x2="830" y2="59"/>
      <rect x="844" y="54" width="10" height="10" rx="1"/>
      <line x1="868" y1="54" x2="878" y2="64"/>
      <line x1="878" y1="54" x2="868" y2="64"/>
    </g>
  </g>

  <!-- Outer Border -->
  <rect x="6" y="42" width="888" height="240" rx="12" fill="none" stroke="url(#termBorder)" stroke-width="1.5"/>

  <!-- Command Prompt -->
  <text x="28" y="108" class="mono" font-size="13.5">
    <tspan fill="#f5c542" font-weight="700">ayuVcoder@decoder</tspan><tspan fill="#9a87bd">:</tspan><tspan fill="#b388ff">~$</tspan><tspan fill="#f3edf9"> cat focus.md</tspan>
  </text>

  <!-- Focus Entries -->
  <g class="sans" font-size="13.5" fill="#e6dff2">
    <text x="28" y="140" class="mono" fill="#f5c542">&#9656;</text>
    <text x="48" y="140">Pursuing Integrated MCA at Gurugram University</text>

    <text x="28" y="168" class="mono" fill="#f5c542">&#9656;</text>
    <text x="48" y="168">Crafting responsive web projects using HTML5, CSS3 &amp; JavaScript</text>

    <text x="28" y="196" class="mono" fill="#f5c542">&#9656;</text>
    <text x="48" y="196">Strengthening core JavaScript logic and clean UI architecture</text>

    <text x="28" y="224" class="mono" fill="#f5c542">&#9656;</text>
    <text x="48" y="224">Next milestone: Expanding into backend development with Python &amp; MySQL</text>

    <text x="28" y="252" class="mono" fill="#f5c542">&#9656;</text>
    <text x="48" y="252">Active in coding challenges, hackathons, and web development internships</text>
  </g>
</svg>
"""


def main() -> None:
    output_dir = Path("assets")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "stats-row.svg").write_text(STATS_ROW_SVG, encoding="utf-8")
    (output_dir / "focus.svg").write_text(FOCUS_SVG, encoding="utf-8")
    print("Generated stats-row.svg and focus.svg.")


if __name__ == "__main__":
    main()
    
