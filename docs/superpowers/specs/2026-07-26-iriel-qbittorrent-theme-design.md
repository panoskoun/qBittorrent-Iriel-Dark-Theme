# Iriel — Vercel/Geist-inspired Dark Theme for qBittorrent

## Overview

Iriel is a dark theme for qBittorrent inspired by Vercel's Geist design system. It targets both the desktop Qt client (`.qbtheme` bundle) and the WebUI (standalone CSS), using a shared color token system to ensure visual consistency.

## Color Palette

Core Vercel Geist dark palette adapted for qBittorrent readability:

| Token | Hex | Usage |
|-------|-----|-------|
| `bg-100` | `#0a0a0a` | Main background, sidebar |
| `bg-200` | `#000000` | Deeper panels, modal overlays |
| `gray-100` | `#1a1a1a` | Cards, input backgrounds |
| `gray-200` | `#1f1f1f` | Hover states, secondary surfaces |
| `gray-300` | `#292929` | Borders, dividers |
| `gray-400` | `#2e2e2e` | Stronger borders, disabled |
| `gray-500` | `#454545` | Icon defaults |
| `gray-600` | `#878787` | Placeholder text |
| `gray-700` | `#8f8f8f` | Disabled text |
| `gray-800` | `#7d7d7d` | Tertiary text |
| `gray-900` | `#a1a1a1` | Secondary text |
| `gray-1000` | `#ededed` | Primary text |
| `blue` | `#0070f3` | Links, selection, active tabs |
| `blue-soft` | `#0047a1` | Hover for accent |
| `green` | `#3fb950` | Downloading, success |
| `orange` | `#d29922` | Warning, stalled |
| `red` | `#f85149` | Error, critical |
| `purple` | `#bc8cff` | Checking, queued |

## Project Structure

```
iriel/
├── tokens/
│   └── colors.json          # Single source of truth for all colors
├── src/
│   ├── desktop/
│   │   ├── stylesheet.qss   # Qt stylesheet (may use token placeholders)
│   │   └── config.json      # Qt palette + qBittorrent-specific colors
│   └── webui/
│       └── iriel-webui.css  # Standalone CSS for WebUI
├── tools/
│   ├── build.py             # Python build script (token compilation, QSS/CSS gen, .qbtheme bundling)
│   ├── make-resource.py     # .qbtheme bundler (from qbt-theme, uses uitheme prefix)
│   └── rcc/                 # Qt6 rcc binary (bundled for portability)
├── screenshots/
│   ├── desktop.png
│   └── webui.png
├── .github/
│   └── workflows/
│       └── release.yml      # Build + release on tags
├── .gitignore
├── justfile                 # Build automation
├── LICENSE
└── README.md
```

## Desktop Theme (QSS + config.json)

The `.qbtheme` bundle contains:
- `config.json` — Maps palette to Qt QPalette color roles and qBittorrent-specific colors (transfer list states, log levels)
- `stylesheet.qss` — Qt stylesheet covering all major widget groups: menus, toolbar, status bar, transfer list, tabs, scrollbars, dialogs, buttons, inputs
- `icons/` — Custom SVG icons using qBittorrent's standard icon names (e.g., `download.svg`, `configure.svg`, `task-complete.svg`)

QSS targets: `QMainWindow`, `QMenuBar`, `QMenu`, `QToolBar`, `QStatusBar`, `QTreeView` (transfer list), `QTabWidget`, `QScrollBar`, `QPushButton`, `QLineEdit`, `QComboBox`, `QProgressBar`, `QSplitter`, `QCheckBox`, `QRadioButton`, and their hover/active/disabled states.

Icons are bundled at the `uitheme` resource prefix (`:/uitheme/icons/`) so qBittorrent's icon lookup system can find them by their standard names.

## WebUI Theme (CSS)

Standalone CSS file targeting the qBittorrent WebUI DOM structure. Compatible with:
- Reverse proxy injection (theme.park-style)
- Stylus browser extension
- Docker mods (linuxserver, etc.)

Same token source ensures visual consistency with desktop theme.

## Build Pipeline

| Step | Tool | Output |
|------|------|--------|
| Compile tokens | `build.py` | `config.json` + CSS variables |
| Generate WebUI CSS | `build.py` | `iriel-webui.css` |
| Package .qbtheme | `build.py --qbtheme-only` → `make-resource.py` → `rcc` | `iriel.qbtheme` |
| Release | GitHub Actions | `.qbtheme` + `.css` attached to release |

Local development: `just build` (or `python tools/build.py`).
CI: GitHub Actions workflows build on push to main and publish on tagged releases.

## Skills for Maintenance

- `qbtheme-build` — Skill for building and testing .qbtheme bundles
- `iriel-color-management` — Skill for updating and maintaining color tokens
- `qbittorrent-testing` — Skill for previewing and verifying theme changes in qBittorrent

## Future Considerations

- Light theme variant

## Scope

This project covers:
1. Project scaffolding and build tooling
2. Desktop client theme (Qt .qbtheme)
3. WebUI theme (CSS)
4. CI/CD for automated builds and releases
5. Documentation (README, screenshots, usage guide)
