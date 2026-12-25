import base64
import io
from pathlib import Path
from PIL import Image, ImageOps


def load_avatar_base64() -> str:
    candidates = [
        Path("assets/Avatar.png"),
        Path("assets/avatar.png"),
        Path("Avatar.png"),
        Path("avatar.png"),
    ]
    avatar_path = next((p for p in candidates if p.exists()), None)
    if avatar_path is None:
        raise FileNotFoundError("Avatar.png not found in assets/ or repository root.")

    with Image.open(avatar_path) as img:
        img = img.convert("RGBA")
        fitted = ImageOps.fit(
            img,
            (360, 360),
            method=Image.Resampling.LANCZOS,
            centering=(0.5, 0.4),
        )
        buffer = io.BytesIO()
        fitted.save(buffer, format="PNG", optimize=True)
        return base64.b64encode(buffer.getvalue()).decode("ascii")


SVG_TEMPLATE = """<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 900 320" width="900" height="320" role="img" aria-label="Ayushman Verma — Web Developer Workstation">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0d081a"/>
      <stop offset="55%" stop-color="#170e2e"/>
      <stop offset="100%" stop-color="#0e091f"/>
    </linearGradient>

    <linearGradient id="borderGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f5c542"/>
      <stop offset="45%" stop-color="#b88628"/>
      <stop offset="75%" stop-color="#7c4dff"/>
      <stop offset="100%" stop-color="#f5c542"/>
    </linearGradient>

    <linearGradient id="nameGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#fff6d6"/>
      <stop offset="60%" stop-color="#f5c542"/>
      <stop offset="100%" stop-color="#e3a82b"/>
    </linearGradient>

    <radialGradient id="avatarBg" cx="50%" cy="40%" r="65%">
      <stop offset="0%" stop-color="#2f1c59"/>
      <stop offset="100%" stop-color="#120a24"/>
    </radialGradient>

    <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M 28 0 L 0 0 0 28" fill="none" stroke="#3b2669" stroke-width="0.6" stroke-opacity="0.35"/>
    </pattern>

    <clipPath id="cardClip">
      <rect x="6" y="6" width="888" height="308" rx="14"/>
    </clipPath>

    <clipPath id="avatarClip">
      <rect x="646" y="62" width="212" height="208" rx="10"/>
    </clipPath>

    <style>
      .mono { font-family: 'Cascadia Code', Consolas, 'Liberation Mono', Menlo, monospace; }
      .sans { font-family: 'Segoe UI', Roboto, Ubuntu, Cantarell, Arial, sans-serif; }
      .cursor { animation: blink 1.1s step-end infinite; }
      @keyframes blink {
        0%, 50% { opacity: 1; }
        50.01%, 100% { opacity: 0; }
      }
      .pulse { animation: glow 2.4s ease-in-out infinite; }
      @keyframes glow {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.35; }
      }
    </style>
  </defs>

  <g clip-path="url(#cardClip)">
    <rect x="6" y="6" width="888" height="308" fill="url(#bgGrad)"/>
    <rect x="6" y="42" width="888" height="272" fill="url(#grid)"/>

    <!-- Workstation Top Bar (Zero Apple UI) -->
    <rect x="6" y="6" width="888" height="36" fill="#1b1136"/>
    <line x1="6" y1="42" x2="894" y2="42" stroke="#453075" stroke-width="1"/>

    <text x="26" y="29" class="mono" font-size="13" fill="#f5c542" letter-spacing="0.5">&gt;_ ayuVcoder :: workstation</text>

    <!-- Minimal Flat Window Controls -->
    <g stroke="#b8a5d6" stroke-width="1.4" stroke-linecap="round" fill="none">
      <line x1="818" y1="24" x2="830" y2="24"/>
      <rect x="844" y="19" width="10" height="10" rx="1"/>
      <line x1="868" y1="19" x2="878" y2="29"/>
      <line x1="878" y1="19" x2="868" y2="29"/>
    </g>
  </g>

  <!-- Outer Gold-Violet Card Border -->
  <rect x="6" y="6" width="888" height="308" rx="14" fill="none" stroke="url(#borderGrad)" stroke-width="1.8"/>

  <!-- Left Column Identity Block -->
  <text x="36" y="80" class="mono" font-size="12" fill="#e6b94c" letter-spacing="2.4">HELLO WORLD, I'M</text>

  <text x="36" y="126" class="sans" font-size="40" font-weight="800" fill="url(#nameGrad)">Ayushman Verma</text>

  <text x="36" y="156" class="mono" font-size="18" font-weight="700" fill="#b388ff">@ayuVcoder<tspan class="cursor" fill="#f5c542">_</tspan></text>

  <text x="36" y="188" class="sans" font-size="14.5" font-weight="600" fill="#ede7f6">Web Developer  |  MCA (Integrated) Student at Gurugram University</text>

  <text x="36" y="212" class="sans" font-size="13.5" fill="#b6a8cf">Decoding ideas into clean, responsive, and functional websites.</text>

  <text x="36" y="244" class="mono" font-size="10.5" fill="#9a87bd" letter-spacing="1.4">ACTIVE TOOLKIT</text>

  <!-- Verified Skill Pills -->
  <g class="mono" font-size="12" fill="#f5d576" text-anchor="middle">
    <rect x="36" y="254" width="68" height="28" rx="6" fill="#21143d" stroke="#d49a2a" stroke-width="1"/>
    <text x="70" y="272">HTML5</text>

    <rect x="114" y="254" width="62" height="28" rx="6" fill="#21143d" stroke="#d49a2a" stroke-width="1"/>
    <text x="145" y="272">CSS3</text>

    <rect x="186" y="254" width="104" height="28" rx="6" fill="#21143d" stroke="#d49a2a" stroke-width="1"/>
    <text x="238" y="272">JavaScript</text>

    <rect x="300" y="254" width="54" height="28" rx="6" fill="#21143d" stroke="#d49a2a" stroke-width="1"/>
    <text x="327" y="272">Git</text>

    <rect x="364" y="254" width="84" height="28" rx="6" fill="#21143d" stroke="#d49a2a" stroke-width="1"/>
    <text x="406" y="272">VS Code</text>
  </g>

  <!-- Right Column Portrait Card -->
  <rect x="642" y="58" width="220" height="216" rx="13" fill="#180f2e" stroke="#f5c542" stroke-width="1.6"/>
  <rect x="646" y="62" width="212" height="208" rx="10" fill="url(#avatarBg)"/>
  <image
    href="data:image/png;base64,__AVATAR_B64__"
    xlink:href="data:image/png;base64,__AVATAR_B64__"
    x="646"
    y="62"
    width="212"
    height="208"
    preserveAspectRatio="xMidYMid slice"
    clip-path="url(#avatarClip)"
  />

  <!-- Status Caption -->
  <circle cx="648" cy="292" r="3.5" fill="#4ade80" class="pulse"/>
  <text x="658" y="296" class="mono" font-size="10.2" fill="#c4b5e0">USER: ayuVcoder // Gurugram, India</text>
</svg>
"""


def main() -> None:
    avatar_b64 = load_avatar_base64()
    output_dir = Path("assets")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "hero.svg"
    output_file.write_text(
        SVG_TEMPLATE.replace("__AVATAR_B64__", avatar_b64),
        encoding="utf-8",
    )
    print(f"Generated {output_file} successfully.")


if __name__ == "__main__":
    main()
    
