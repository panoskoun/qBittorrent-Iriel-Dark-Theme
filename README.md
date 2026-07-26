# Iriel — Vercel Geist Dark Theme for qBittorrent

A dark theme for [qBittorrent](https://www.qbittorrent.org/) inspired by Vercel's Geist design system. Available for both the desktop Qt client and WebUI.

## Preview

[Screenshots coming soon](screenshots/)

## Features

- **Desktop client** — Full `.qbtheme` bundle with QSS stylesheet and Qt palette config
- **WebUI** — Standalone CSS for browser-based interface
- **Vercel Geist palette** — Faithful to the Geist dark color system with adjustments for readability
- **Single source of truth** — `tokens/colors.json` drives both desktop and WebUI themes

## Installation

### Desktop Client

1. Download `iriel.qbtheme` from the [latest release](https://github.com/YOUR_USER/iriel/releases/latest)
2. Open qBittorrent → **Tools** → **Preferences** → **Behaviour**
3. Check **"Use custom UI Theme"** and select the downloaded `.qbtheme` file
4. Click **Apply** and **restart** qBittorrent

### WebUI

#### Via Docker (linuxserver image)

```yaml
environment:
  - DOCKER_MODS=ghcr.io/themepark-dev/theme.park:qbittorrent
  - TP_THEME=iriel
```

#### Via Stylus (browser extension)

1. Install [Stylus](https://add0n.com/stylus.html)
2. Create a new style for your qBittorrent WebUI domain
3. Paste the contents of `iriel-webui.css`

#### Via Reverse Proxy Subfilter

```nginx
sub_filter '</body>' '<link rel="stylesheet" type="text/css" href="/path/to/iriel-webui.css"></body>';
sub_filter_once on;
```

## Building from Source

### Prerequisites

- Python 3.10+
- Qt6 `rcc` (for .qbtheme bundle — optional, only needed for desktop theme)

### Build Commands

```bash
just build       # Generate config.json and WebUI CSS from tokens
just build-variant blue   # Build with a specific accent variant (blue, green, purple, orange, red)
just qbtheme     # Build .qbtheme bundle (requires rcc)
just all         # Full build
```

Or manually:

```bash
python tools/build.py
python tools/build.py --variant green
```

### Project Structure

```
iriel/
├── tokens/               # Color tokens (single source of truth)
│   └── colors.json
├── src/
│   ├── desktop/          # Desktop theme files
│   │   ├── stylesheet.qss
│   │   ├── config.json
│   │   └── icons/        # SVG icon set (sourced from supericons.dev)
│   └── webui/            # WebUI theme
│       └── iriel-webui.css
├── tools/                # Build tooling
│   ├── build.py
│   ├── make-resource.py
│   └── rcc/                 # Qt6 rcc binary (bundled for portability)
├── screenshots/
├── .github/workflows/    # CI/CD
├── justfile              # Build automation
└── README.md
```

## Color Palette

| Token | Color | Usage |
|-------|-------|-------|
| `bg-100` | `#0a0a0a` | Main background |
| `bg-200` | `#000000` | Deep panels |
| `gray-100` | `#1a1a1a` | Card surfaces |
| `gray-300` | `#292929` | Borders |
| `gray-500` | `#454545` | Icon defaults |
| `gray-900` | `#a1a1a1` | Secondary text |
| `gray-1000` | `#ededed` | Primary text |
| `blue` | `#0070f3` | Accent / links |
| `green` | `#3fb950` | Downloading |
| `orange` | `#d29922` | Warning |
| `red` | `#f85149` | Error |
| `purple` | `#bc8cff` | Checking/Queued |

## Development

See [maintenance skills](.opencode/skills/) for detailed workflows.

## License

MIT