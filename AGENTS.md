# Iriel Theme — Agent Knowledge Base

## Project Structure

```
iriel/
├── tokens/colors.json        # Color tokens — single source of truth
├── src/
│   ├── desktop/              # Desktop theme source files
│   │   ├── config.json       # Qt palette + color mappings (folder theme install)
│   │   ├── stylesheet.qss    # Qt stylesheet — all CSS changes go here
│   │   └── icons/            # SVG icon set
│   │       ├── downloading.svg   # Green down-arrow, active download
│   │       ├── uploading.svg     # Orange up-arrow, active upload
│   │       ├── stalledDL.svg     # Orange down-arrow, stalled
│   │       ├── stalledUP.svg     # Orange up-arrow, stalled
│   │       ├── paused.svg        # Gray pause icon
│   │       ├── error.svg         # Red X icon
│   │       ├── torrent-stop.svg  # Amber stop icon (color: #f59e0b)
│   │       └── ...               # 90+ SVG icons total
│   └── webui/               # WebUI CSS source
├── dist/                    # Build outputs (not tracked)
│   ├── config.json          # Generated from tokens/colors.json
│   ├── iriel-webui.css      # Generated WebUI CSS
│   └── iriel.qbtheme        # Qt binary resource bundle
├── tools/
│   ├── build.py             # Main build script — generates dist/ from tokens
│   ├── make-resource.py     # Creates .qbtheme bundle via rcc
│   ├── fix_icons.py         # Icon recoloring utility
│   └── rcc/                 # Bundled Qt6 rcc binary
└── screenshots/
    └── preview.png          # README header image
```

## Build Pipeline

```bash
python tools/build.py --qbtheme-only   # Full build: config.json + WebUI CSS + .qbtheme
```

`build.py` reads `tokens/colors.json` → generates `dist/config.json` and `dist/iriel-webui.css`.
`make-resource.py` + `rcc` package `stylesheet.qss` + `dist/config.json` + icons into `.qbtheme`.

## Critical Knowledge

### Config vs Tokens
- `tokens/colors.json` is the **canonical source** for palette colors.
- `build.py` generates `dist/config.json` from tokens — values are hardcoded in `generate_config_json()`.
- `src/desktop/config.json` is used ONLY for folder-based theme installation (point qBittorrent at the directory). It must be kept in sync manually.
- PiecesBar colors (`PiecesBar.Border`, `PiecesBar.Piece`, etc.) and `ProgressBar` color are **hardcoded in `build.py` lines 82-86**, not from tokens.

### Qt QSS Limitations
- **No animations/transitions** — QSS is purely static. No `@keyframes`, `transition`, `box-shadow`, or glow effects.
- **No SMIL in QIcon** — SVG `<animate>` tags work only in live `QSvgWidget`, not in `QIcon`/`QPixmap` (which caches a single rasterized frame). Animated SVG icons are not possible from the theme side.
- **QProgressBar::chunk** — loses native `background-color` when any QSS property is set; must set it explicitly.
- **Custom widgets** — `PiecesBar` is QPainter-drawn C++ code. Its 1px border (via `drawRect`/`addRect`) cannot be rounded or removed via QSS. Border color is set via `PiecesBar.Border` in config.json.
- **Status bar separators** — qBittorrent's `statusbar.cpp` applies widget-level stylesheet that overrides app QSS for `QFrame` children. Palette changes may also be ineffective.

### Theme Color Values

| Role | Value | Notes |
|------|-------|-------|
| Main background | `#050505` | QWidget, QMainWindow, etc. |
| Accent blue | `#0070f3` | Links, highlights, piece bar fill |
| Downloading | `#3fb950` | Green |
| Uploading | `#d29922` | Orange/gold |
| Error | `#f85149` | Red |
| Purple | `#bc8cff` | Checking/Queued |
| PiecesBar.Border | `#050505` | Matches background = invisible |
| ProgressBar fill | `#0070f3` | Blue, matches piece bar fill |

### Icon Color Conventions
- **Downloading** → green `#237030`
- **Uploading/Seeding** → orange `#d29922`
- **Paused/Stopped** → gray `#8b949e`
- **Error** → red `#b82e2e`
- **Completed** → green `#237030`
- **Stop** → amber `#f59e0b` (not red, to distinguish from error)
- Icons sourced from Supericons (Lucide, Material, Tabler sets)

### Font
- Geist typeface by Vercel. QSS references `"Geist Variable", Geist` in `font-family`.
- Install from `tools/geist-font/` or download from github.com/vercel/geist-font.

### Previous Fixes
- Status bar QFrame dividers: hidden via `qproperty-frameShape: 0` + `max-width: 0px`
- Progress bar chunk rounded corners: `QProgressBar::chunk { border-radius: 6px }`
- Pieces bar sharp edges: `PiecesBar.Border` set to `#050505` (invisible border)
- Torrent-stop icon: stroke changed `#b82e2e` → `#f59e0b` (amber)
