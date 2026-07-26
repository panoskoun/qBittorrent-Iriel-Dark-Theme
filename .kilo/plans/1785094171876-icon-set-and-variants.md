# Iriel — Icon Set & Accent Variants Plan

## Goal

Add a custom SVG icon set (sourced from supericons.dev) and support multiple accent color variants to the Iriel qBittorrent theme. Only the dark theme is in scope — no light variant.

## Background

The project is fully scaffolded and all 8 original tasks are complete. The design spec lists two future considerations that are now being addressed:
- Custom SVG icon set replacing default icons with Geist-style line icons
- Multiple accent color variants (green, purple, etc.)

## Decisions

- **Icon source:** [supericons.dev](https://supericons.dev/) — 20,000+ curated SVG icons across 10 libraries (Lucide, Material Symbols, Tabler, Simple Icons, etc.)
- **No light theme variant** — out of scope
- **Icons are bundled** into the `.qbtheme` package and referenced as inline SVGs or CSS background images in the WebUI CSS
- **Accent variants** are defined as alternative palettes in `tokens/colors.json`, selected at build time via a `--variant` flag

## Tasks

### Task A: Source and bundle SVG icons

- [ ] Identify the icon set needed for qBittorrent WebUI and desktop client (see icon list below)
- [ ] Download SVGs from supericons.dev for each icon
- [ ] Place SVGs in `src/desktop/icons/` with Geist-style naming (e.g., `icon-download.svg`, `icon-upload.svg`)
- [ ] Update `build.py` to copy icons into the `.qbtheme` bundle during `qbtheme` build
- [ ] Update `make-resource.py` to include the `icons/` directory in the resource bundle
- [ ] Update `iriel-webui.css` to reference icons via CSS `background-image` or inline SVG where needed

**Icons needed for qBittorrent:**

| Icon | Usage |
|------|-------|
| download | Downloading torrents |
| upload | Uploading torrents |
| pause | Pause torrent |
| play | Resume torrent |
| stop | Stop torrent |
| trash | Remove torrent |
| plus | Add torrent |
| settings | Preferences |
| search | Search torrents |
| filter | Filter torrents |
| sort | Sort torrents |
| chevron-down | Expand/collapse |
| chevron-right | Navigation expand |
| check | Completed |
| x | Error/close |
| alert | Warning |
| info | Information |
| folder | Category folder |
| tag | Tags/labels |
| clock | Stalled/queued |
| spinner | Checking/loading |
| menu | Sidebar toggle |
| sun | Visibility toggle |
| moon | Visibility toggle |
| maximize | Fullscreen |
| minimize | Minimize |
| close | Close dialog |
| ok | Confirm/apply |
| cancel | Cancel dialog |

### Task B: Add accent color variants

- [ ] Add variant definitions to `tokens/colors.json` (e.g., `blue`, `green`, `purple`, `orange` accent palettes)
- [ ] Update `build.py` to accept `--variant <name>` flag and generate CSS/config for the selected variant
- [ ] Update `justfile` with `build --variant <name>` target
- [ ] Update `README.md` to document variant selection
- [ ] Update `.github/workflows/build.yml` and `release.yml` to support variant builds

### Task C: Minor fixes

- [ ] Commit the CRLF→LF whitespace fix in `src/webui/iriel-webui.css`
- [ ] Add task 7 entry to `.superpowers/sdd/progress.md`

## Constraints

- Only dark theme — no light variant
- All colors must derive from `tokens/colors.json` as single source of truth
- No external runtime dependencies beyond Python 3 and rcc
- Icons must be SVG (scalable, Geist-style line icons)
- Accents must maintain WCAG contrast ratios against the dark background

## Validation

- Run `just build` and verify all generated files are correct
- Run `just all` and verify the `.qbtheme` bundle includes icons
- Verify each accent variant generates correct CSS variables
- Verify WebUI CSS references icons correctly