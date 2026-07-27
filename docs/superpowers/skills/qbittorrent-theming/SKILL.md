# qBittorrent Theming

## When to use
Use this skill when creating, editing, or debugging qBittorrent desktop themes (.qss, config.json, SVG icons, .qbtheme bundles) or WebUI CSS. This covers all theming work for the Iriel/Vercel Geist dark theme project.

## Platform
**OS**: Windows 11, **Shell**: pwsh  
**qBittorrent target**: 4.6.0+ (Qt6)  
**Project root**: `C:\Vibe coding projects\qbittorrent-theme`

## Critical Rules (must follow)

### 1. SVG icons MUST use hardcoded colors — NEVER `currentColor`
**Qt's QSvgRenderer does NOT support `currentColor`.** The CSS `currentColor` keyword requires CSS cascade/inheritance support that Qt's SVG engine lacks. When qBittorrent loads an SVG icon and renders it via `QIcon(path)` → `QSvgRenderer`, `currentColor` resolves to black (`#000000`) at render time, NOT the foreground text color.

**Evidence**: All successful qBittorrent themes (Catppuccin, Dracula, Morpheus, MahdiMirzadeh) use hardcoded hex `fill`/`stroke` colors in their SVGs. qBittorrent's own built-in SVGs use hardcoded Primer palette colors (`#1e90ff` blue, etc.). Some third-party theme devs work around this with SVG string replacement (`svg.replace("currentColor", color)`) before loading, but qBittorrent does NOT do runtime color substitution.

**Fix**: Replace `currentColor` with the appropriate hardcoded hex value for each icon's semantic meaning.

### 2. Semantic color mapping for status icons
Status icons appear in the transfer list rows and should use the same semantic colors as the row state:

| State | Color | Hex |
|-------|-------|-----|
| Downloading / Uploading (active) | Green | `#3fb950` |
| Paused / Stopped | Gray | `#8b949e` |
| Queued | Blue | `#58a6ff` |
| Stalled (DL/UP) | Orange | `#d29922` |
| Error / Tracker error | Red | `#f85149` |
| Slow speed | Orange | `#d29922` |
| Slow off | Gray | `#8b949e` |
| Connected | Green | `#3fb950` |
| Disconnected | Gray | `#8b949e` |
| Firewalled | Red | `#f85149` |
| Tracker warning | Orange | `#d29922` |
| Trackerless | Gray | `#8b949e` |
| Complete / Checked | Green | `#3fb950` |
| Magnet | Purple | `#bc8cff` |
| Speedometer | Gray | `#8b949e` |

### 3. Progress bar text clipping — root cause
The progress bar in the transfer list is painted by `ProgressBarPainter` (qBittorrent source: `src/gui/progressbarpainter.cpp`), which creates a `QStyleOptionProgressBar` and draws via `QApplication::style()->drawControl(QStyle::CE_ProgressBar, ...)`. The QSS for `QProgressBar` IS applied to this painting.

**Text clips on the RIGHT side (the `%` character)** because:
- `QProgressBar { border: 1px solid ... }` reduces the internal content width by 2px (1px left + 1px right border)
- The style draws the border AND uses the border-reduced rect for the text
- In narrow progress columns (~60-100px wide), this 2px loss can push text rightward, causing the `%` to clip
- Known Qt issue (QTBUG-101474, fixed in Qt 6.3.0, but still affected in some configurations)
- `min-height` changes do NOT affect horizontal clipping — only vertical

**Fix**: Remove `border` from `QProgressBar`, set `border: none`. Use subtle visual separation via the chunk on dark background instead of a full border. Add `padding: 0 4px` for text breathing room.

### 4. Config.json palette — transfer list row colors
The `config.json` colors section controls:
- `TransferList.*` — text colors for each torrent state in the transfer list
- `ProgressBar` — chunk color (overridable per-torrent state)
- `Palette.*` — Qt palette entries for the application

These colors are read at startup. Changes require a restart or theme reload.

### 5. RCC bundling rules
- `.qbtheme` is a Qt RCC binary resource mounted at `:/uitheme/`
- Build with: `rcc --binary resources.qrc -o theme.qbtheme`
- Must contain: `stylesheet.qss`, `config.json`
- May contain: `icons/*.svg`, `icons/dark/*.svg`
- The `FolderThemeSource` (dev mode) rewrites `:/uitheme/` to absolute paths

### 6. SVG icon format conventions
Two SVG styles are used in this project:
- **Material style**: `fill="<color>"`, complex path data, `viewBox="0 -960 960 960"`, `height="24" width="24"`  
- **Feather/Lucide style**: `stroke="<color>" fill="none"`, simple paths, `viewBox="0 0 24 24"`, `stroke-width="2" stroke-linecap="round" stroke-linejoin="round"`

Keep icons monochrome (single fill or stroke color, no multi-color paths). The consistent appearance is key.

## Icon Sourcing — Supericons Only

**All SVG icons MUST be fetched from Supericons (https://supericons.dev) — no exceptions.**
No manual icon creation, no alternative sources. This is enforced.

### Workflow

1. **Search for an icon**:
   ```
   node tools/supericons/get-icon.js search "<description>" [library] [style]
   ```
   Example: `node tools/supericons/get-icon.js search "stop square media-stop" lucide outline`
   Returns results with icon IDs, preview links, and SVG code.

2. **Fetch an icon**:
   ```
   node tools/supericons/get-icon.js get "<icon-id>" <library>
   ```
   Example: `node tools/supericons/get-icon.js get "square-stop" lucide`
   Returns the full SVG with metadata.

3. **Save the SVG** to `src/desktop/icons/<name>.svg` with these required modifications:
   - Remove the `<class>` attribute from the `<svg>` tag
   - Replace `currentColor` with the appropriate hardcoded hex color:
     - Status icons (torrent states): use semantic colors per section 2 above
     - UI action icons: use `#ffffff` (white) for toolbar/button icons
   - Keep the one-line SVG format (no newlines inside the SVG)
   - Ensure `viewBox`, `width`, and `height` attributes are present

### MCP Configuration
The project includes `opencode.jsonc` with Supericons MCP configured. When working in an MCP-capable agent, the tools `search_icons`, `get_icon`, `recommend_icons`, and `list_libraries` are available directly.

### Supported Libraries
Prefer Lucide outline icons for consistency with the existing set. Other available libraries: tabler, phosphor, heroicons, bootstrap, iconoir, ionicons, material, simpleicons, mingcute.

## Build Commands
- `cd project_root && python tools/build.py` — full build: tokens → QSS + config → .qbtheme
- `cd project_root && python tools/build.py --qbtheme-only` — build including .qbtheme bundle
- `cd project_root && python tools/make-resource.py` — just bundle .qbtheme from existing files
- Output goes to `dist/` directory

## Verification
- Check icon count: `ls src/desktop/icons/*.svg | wc -l` (should be 88)
- Check for currentColor: `rg "currentColor" src/desktop/icons/` (should be 0 matches)
- All SVGs must be sourced from Supericons (check `node tools/supericons/get-icon.js`)
- Rebuild and reinstall the .qbtheme to test in qBittorrent
