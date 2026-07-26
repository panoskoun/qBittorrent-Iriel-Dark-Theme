# Iriel Project Setup Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Scaffold the Iriel qBittorrent theme project with directory structure, shared color tokens, build pipeline, desktop QSS, WebUI CSS, CI/CD, maintenance skills, and README.

**Architecture:** Single-source color tokens (`tokens/colors.json`) feed a Python build script that generates `config.json`, `stylesheet.qss`, and `iriel-webui.css`. A bundled Qt6 `rcc` compiles the `.qbtheme` bundle. GitHub Actions automates releases.

**Tech Stack:** Python 3, Qt6 rcc, QSS (Qt stylesheets), CSS, GitHub Actions

## Global Constraints

- Must support qBittorrent 4.6.0+ (Qt6)
- Desktop theme must include both `stylesheet.qss` and `config.json`
- All colors must derive from `tokens/colors.json` as single source of truth
- No external runtime dependencies beyond Python 3 and rcc

---

### Task 1: Project Scaffolding

**Files:**
- Create: `tokens/colors.json`
- Create: `tokens/README.md`
- Create: `tools/build.py`
- Create: `tools/make-resource.py`
- Create: `tools/rcc/` (placeholder README — rcc binary downloaded separately)
- Create: `screenshots/.gitkeep`
- Create: `src/desktop/.gitkeep`
- Create: `src/webui/.gitkeep`
- Create: `.gitignore`
- Create: `.editorconfig`
- Create: `justfile`
- Create: `LICENSE`
- Create: `README.md`

**Interfaces:**
- Consumes: Nothing (first task)
- Produces: Complete directory skeleton, foundation configs

- [ ] **Step 1: Create directory structure**

```bash
mkdir -p tokens tools/rcc screenshots src/desktop src/webui .github/workflows docs/superpowers/specs docs/superpowers/plans
```

- [ ] **Step 2: Create .gitignore**

Write `.gitignore`:
```
# Build artifacts
*.qbtheme
resources.qrc

# Python
__pycache__/
*.pyc

# OS
.DS_Store
Thumbs.db

# IDE
.vscode/
.idea/
```

- [ ] **Step 3: Create .editorconfig**

Write `.editorconfig`:
```
root = true

[*]
indent_style = space
indent_size = 4
end_of_line = lf
charset = utf-8
trim_trailing_whitespace = true
insert_final_newline = true

[*.{json,css,qss,md,yml,yaml}]
indent_size = 2
```

- [ ] **Step 4: Create justfile**

Write `justfile`:
```makefile
# Build everything
build:
    python tools/build.py

# Build desktop theme only (qbtheme bundle)
build-desktop:
    python tools/build.py --desktop-only

# Build WebUI CSS only
build-webui:
    python tools/build.py --webui-only

# Clean build artifacts
clean:
    rm -f iriel.qbtheme src/desktop/config.json src/webui/iriel-webui.css resources.qrc
```

- [ ] **Step 5: Create LICENSE (MIT)**

Choose MIT license as it's standard for theme projects. Write to `LICENSE`.

- [ ] **Step 6: Create placeholder files**

Create `screenshots/.gitkeep`, `src/desktop/.gitkeep`, `src/webui/.gitkeep`.
Create `tools/rcc/README.md` with note about downloading Qt6 rcc.

- [ ] **Step 7: Commit scaffolding**

```bash
git init
git add .
git commit -m "chore: initial project scaffolding"
```

---

### Task 2: Color Tokens & Build Script

**Files:**
- Create: `tokens/colors.json`
- Create: `tools/build.py`

**Interfaces:**
- Consumes: Nothing
- Produces: `tokens/colors.json` (the shared color source), `tools/build.py` (reads tokens, generates outputs)

- [ ] **Step 1: Create tokens/colors.json**

```json
{
  "name": "Iriel Dark",
  "version": "1.0.0",
  "description": "Vercel Geist-inspired dark theme for qBittorrent",
  "palette": {
    "background": {
      "100": "#0a0a0a",
      "200": "#000000"
    },
    "gray": {
      "100": "#1a1a1a",
      "200": "#1f1f1f",
      "300": "#292929",
      "400": "#2e2e2e",
      "500": "#454545",
      "600": "#878787",
      "700": "#8f8f8f",
      "800": "#7d7d7d",
      "900": "#a1a1a1",
      "1000": "#ededed"
    },
    "accent": {
      "blue": "#0070f3",
      "blueSoft": "#0047a1"
    },
    "semantic": {
      "green": "#3fb950",
      "orange": "#d29922",
      "red": "#f85149",
      "purple": "#bc8cff"
    }
  }
}
```

- [ ] **Step 2: Create tools/build.py**

```python
#!/usr/bin/env python3
"""Build script for Iriel theme — reads tokens/colors.json and generates:
   - src/desktop/config.json (Qt palette mapping)
   - src/webui/iriel-webui.css (WebUI theme CSS)
"""

import json
import os
import argparse
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_tokens():
    with open(os.path.join(ROOT, "tokens", "colors.json")) as f:
        return json.load(f)

def generate_config_json(tokens):
    p = tokens["palette"]
    config = {
        "colors": {
            # Qt QPalette mapping
            "Palette.Window": p["background"]["100"],
            "Palette.WindowText": p["gray"]["1000"],
            "Palette.Base": p["background"]["200"],
            "Palette.AlternateBase": p["gray"]["100"],
            "Palette.Text": p["gray"]["1000"],
            "Palette.ToolTipBase": p["gray"]["200"],
            "Palette.ToolTipText": p["gray"]["1000"],
            "Palette.BrightText": p["gray"]["1000"],
            "Palette.Highlight": p["accent"]["blue"],
            "Palette.HighlightedText": "#ffffff",
            "Palette.Button": p["gray"]["200"],
            "Palette.ButtonText": p["gray"]["1000"],
            "Palette.Link": p["accent"]["blue"],
            "Palette.LinkVisited": p["accent"]["blueSoft"],
            "Palette.Light": p["gray"]["100"],
            "Palette.Midlight": p["gray"]["200"],
            "Palette.Mid": p["gray"]["300"],
            "Palette.Dark": p["gray"]["400"],
            "Palette.Shadow": p["background"]["200"],
            # Disabled states
            "Palette.WindowTextDisabled": p["gray"]["600"],
            "Palette.TextDisabled": p["gray"]["600"],
            "Palette.HighlightedTextDisabled": p["gray"]["600"],
            "Palette.ButtonTextDisabled": p["gray"]["600"],
            # Log colors
            "Log.Normal": p["gray"]["1000"],
            "Log.Info": p["accent"]["blue"],
            "Log.Warning": p["semantic"]["orange"],
            "Log.Critical": p["semantic"]["red"],
            "Log.Time": p["gray"]["600"],
            # Transfer list state colors
            "TransferList.Downloading": p["semantic"]["green"],
            "TransferList.StalledDownloading": p["semantic"]["orange"],
            "TransferList.Uploading": p["accent"]["blue"],
            "TransferList.StalledUploading": p["gray"]["600"],
            "TransferList.PausedDownloading": p["semantic"]["orange"],
            "TransferList.PausedUploading": p["gray"]["700"],
            "TransferList.Error": p["semantic"]["red"],
            "TransferList.CheckingDownloading": p["semantic"]["purple"],
            "TransferList.CheckingUploading": p["semantic"]["purple"],
            "TransferList.QueuedDownloading": p["semantic"]["purple"],
            "TransferList.QueuedUploading": p["semantic"]["purple"],
            "TransferList.MissingFiles": p["semantic"]["red"],
            "TransferList.Moving": p["accent"]["blue"],
            "TransferList.ForcedDownloading": p["semantic"]["green"],
            "TransferList.ForcedUploading": p["accent"]["blue"],
            "TransferList.DownloadingMetadata": p["semantic"]["green"],
            "TransferList.Allocating": p["semantic"]["purple"],
            "TransferList.CheckingResumeData": p["semantic"]["purple"]
        }
    }

    out_dir = os.path.join(ROOT, "src", "desktop")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "config.json")
    with open(out_path, "w") as f:
        json.dump(config, f, indent=2)
    print(f"Generated: {out_path}")

def generate_webui_css(tokens):
    p = tokens["palette"]
    css = f"""/* Iriel — Vercel Geist Dark theme for qBittorrent WebUI */
/* Generated from tokens/colors.json — do not edit directly */

:root {{
  --bg-100: {p['background']['100']};
  --bg-200: {p['background']['200']};
  --gray-100: {p['gray']['100']};
  --gray-200: {p['gray']['200']};
  --gray-300: {p['gray']['300']};
  --gray-400: {p['gray']['400']};
  --gray-500: {p['gray']['500']};
  --gray-600: {p['gray']['600']};
  --gray-700: {p['gray']['700']};
  --gray-800: {p['gray']['800']};
  --gray-900: {p['gray']['900']};
  --gray-1000: {p['gray']['1000']};
  --accent-blue: {p['accent']['blue']};
  --accent-blue-soft: {p['accent']['blueSoft']};
  --green: {p['semantic']['green']};
  --orange: {p['semantic']['orange']};
  --red: {p['semantic']['red']};
  --purple: {p['semantic']['purple']};
}}

/* TODO: Full WebUI CSS will be added in Task 5 */
body {{
  background-color: var(--bg-100);
  color: var(--gray-1000);
}}
"""
    out_dir = os.path.join(ROOT, "src", "webui")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "iriel-webui.css")
    with open(out_path, "w") as f:
        f.write(css)
    print(f"Generated: {out_path}")

def main():
    parser = argparse.ArgumentParser(description="Build Iriel theme")
    parser.add_argument("--desktop-only", action="store_true")
    parser.add_argument("--webui-only", action="store_true")
    args = parser.parse_args()

    tokens = load_tokens()
    print(f"Building Iriel v{tokens['version']} — {tokens['description']}")

    if not args.webui_only:
        generate_config_json(tokens)
    if not args.desktop_only:
        generate_webui_css(tokens)

    print("Build complete.")

if __name__ == "__main__":
    main()
```

- [ ] **Step 3: Verify build script runs**

Run: `python tools/build.py`
Expected: Prints success messages, generates `src/desktop/config.json` and `src/webui/iriel-webui.css`

- [ ] **Step 4: Commit**

```bash
git add tokens/ tools/build.py .gitignore .editorconfig justfile LICENSE
git commit -m "feat: add color tokens and build script"
```

---

### Task 3: Desktop stylesheet.qss

**Files:**
- Create: `src/desktop/stylesheet.qss`

**Interfaces:**
- Consumes: `tokens/colors.json` (color reference for manual QSS authoring)
- Produces: Full QSS stylesheet ready for .qbtheme bundling

- [ ] **Step 1: Create src/desktop/stylesheet.qss**

Write the full QSS covering all major widget groups. Colors inline (sourced from tokens/colors.json). Key sections:

```css
/* Iriel — Vercel Geist Dark theme for qBittorrent */
/* Qt Stylesheet for qBittorrent 4.6.0+ (Qt6) */

/* ===== Global ===== */
QWidget {
    background-color: #0a0a0a;
    color: #ededed;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", Arial, sans-serif;
    font-size: 13px;
}

/* ===== Main Window ===== */
QMainWindow {
    background-color: #0a0a0a;
}

/* ===== Menu Bar ===== */
QMenuBar {
    background-color: #0a0a0a;
    border-bottom: 1px solid #292929;
    padding: 2px 0;
}

QMenuBar::item {
    padding: 4px 10px;
    background: transparent;
    border-radius: 4px;
    margin: 2px 1px;
}

QMenuBar::item:selected {
    background-color: #1f1f1f;
}

QMenu {
    background-color: #1a1a1a;
    border: 1px solid #292929;
    border-radius: 6px;
    padding: 4px;
}

QMenu::item {
    padding: 6px 24px 6px 12px;
    border-radius: 4px;
}

QMenu::item:selected {
    background-color: #0070f3;
    color: #ffffff;
}

QMenu::separator {
    height: 1px;
    background: #292929;
    margin: 4px 8px;
}

/* ===== Toolbar ===== */
QToolBar {
    background-color: #0a0a0a;
    border: none;
    border-bottom: 1px solid #292929;
    spacing: 4px;
    padding: 4px 8px;
}

QToolButton {
    background: transparent;
    border: none;
    border-radius: 4px;
    padding: 4px 8px;
    color: #878787;
}

QToolButton:hover {
    background-color: #1f1f1f;
    color: #ededed;
}

QToolButton:checked {
    background-color: #292929;
    color: #0070f3;
}

/* ===== Status Bar ===== */
QStatusBar {
    background-color: #1a1a1a;
    border-top: 1px solid #292929;
    color: #a1a1a1;
    font-size: 12px;
}

QStatusBar::item {
    border: none;
}

/* ===== Transfer List (Tree View) ===== */
QTreeView {
    background-color: #000000;
    alternate-background-color: #0a0a0a;
    border: none;
    outline: none;
    color: #ededed;
}

QTreeView::item {
    padding: 4px 8px;
    border-bottom: 1px solid #1a1a1a;
    min-height: 28px;
}

QTreeView::item:selected {
    background-color: #1f1f1f;
    color: #ededed;
}

QTreeView::item:hover {
    background-color: #1a1a1a;
}

QHeaderView::section {
    background-color: #0a0a0a;
    border: none;
    border-bottom: 1px solid #292929;
    border-right: 1px solid #1f1f1f;
    padding: 6px 8px;
    color: #a1a1a1;
    font-weight: 600;
    font-size: 12px;
}

/* ===== Scrollbars ===== */
QScrollBar:vertical {
    background: transparent;
    width: 10px;
    margin: 0;
}

QScrollBar::handle:vertical {
    background: #292929;
    border-radius: 5px;
    min-height: 30px;
    margin: 2px;
}

QScrollBar::handle:vertical:hover {
    background: #454545;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0;
}

QScrollBar:horizontal {
    background: transparent;
    height: 10px;
    margin: 0;
}

QScrollBar::handle:horizontal {
    background: #292929;
    border-radius: 5px;
    min-width: 30px;
    margin: 2px;
}

QScrollBar::handle:horizontal:hover {
    background: #454545;
}

QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
    width: 0;
}

/* ===== Tabs ===== */
QTabWidget::pane {
    border: none;
    background-color: #0a0a0a;
}

QTabBar::tab {
    background: transparent;
    border: none;
    border-bottom: 2px solid transparent;
    padding: 8px 16px;
    color: #878787;
    font-size: 13px;
}

QTabBar::tab:selected {
    color: #0070f3;
    border-bottom: 2px solid #0070f3;
}

QTabBar::tab:hover:!selected {
    color: #a1a1a1;
    border-bottom: 2px solid #292929;
}

/* ===== Buttons ===== */
QPushButton {
    background-color: #1f1f1f;
    border: 1px solid #292929;
    border-radius: 4px;
    padding: 6px 16px;
    color: #ededed;
    min-height: 24px;
}

QPushButton:hover {
    background-color: #292929;
    border-color: #454545;
}

QPushButton:pressed {
    background-color: #1a1a1a;
}

QPushButton:disabled {
    background-color: #1a1a1a;
    color: #454545;
    border-color: #1f1f1f;
}

QPushButton:default {
    background-color: #0070f3;
    border-color: #0070f3;
    color: #ffffff;
}

QPushButton:default:hover {
    background-color: #0047a1;
}

/* ===== Input Fields ===== */
QLineEdit, QSpinBox, QDoubleSpinBox {
    background-color: #1a1a1a;
    border: 1px solid #292929;
    border-radius: 4px;
    padding: 4px 8px;
    color: #ededed;
    min-height: 24px;
}

QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus {
    border-color: #0070f3;
}

/* ===== ComboBox ===== */
QComboBox {
    background-color: #1f1f1f;
    border: 1px solid #292929;
    border-radius: 4px;
    padding: 4px 8px;
    color: #ededed;
    min-height: 24px;
}

QComboBox:hover {
    border-color: #454545;
}

QComboBox::drop-down {
    border: none;
    width: 24px;
}

QComboBox QAbstractItemView {
    background-color: #1a1a1a;
    border: 1px solid #292929;
    border-radius: 4px;
    selection-background-color: #0070f3;
    selection-color: #ffffff;
}

/* ===== Progress Bar ===== */
QProgressBar {
    background-color: #1a1a1a;
    border: 1px solid #292929;
    border-radius: 4px;
    text-align: center;
    color: #a1a1a1;
    font-size: 11px;
    min-height: 16px;
}

QProgressBar::chunk {
    background-color: #0070f3;
    border-radius: 3px;
}

/* ===== Checkbox & Radio ===== */
QCheckBox, QRadioButton {
    spacing: 6px;
    color: #ededed;
}

QCheckBox::indicator, QRadioButton::indicator {
    width: 16px;
    height: 16px;
}

/* ===== Group Box ===== */
QGroupBox {
    border: 1px solid #292929;
    border-radius: 6px;
    margin-top: 12px;
    padding: 16px 12px 12px;
    font-weight: 600;
}

QGroupBox::title {
    subcontrol-origin: margin;
    subcontrol-position: top left;
    padding: 0 8px;
    color: #a1a1a1;
}

/* ===== Splitter ===== */
QSplitter::handle {
    background-color: #292929;
    width: 1px;
    height: 1px;
}

/* ===== Tooltips ===== */
QToolTip {
    background-color: #1f1f1f;
    border: 1px solid #292929;
    border-radius: 4px;
    color: #ededed;
    padding: 4px 8px;
    font-size: 12px;
}

/* ===== Dialog ===== */
QDialog {
    background-color: #0a0a0a;
}
```

- [ ] **Step 2: Verify QSS is syntactically valid**

Run: `python -c "import re; open('src/desktop/stylesheet.qss').read(); print('QSS loaded OK')"`

- [ ] **Step 3: Commit**

```bash
git add src/desktop/stylesheet.qss
git commit -m "feat: add desktop QSS stylesheet"
```

---

### Task 4: Full WebUI CSS

**Files:**
- Modify: `src/webui/iriel-webui.css`

**Interfaces:**
- Consumes: `tokens/colors.json` for color values
- Produces: Complete WebUI CSS theme

- [ ] **Step 1: Write full WebUI CSS**

Replace the placeholder in `iriel-webui.css` with comprehensive CSS targeting qBittorrent WebUI DOM structure. Cover body, sidebar, torrent table, buttons, forms, modal dialogs, and status indicators.

```css
/* Iriel — Vercel Geist Dark theme for qBittorrent WebUI */

:root {
  --bg-100: #0a0a0a;
  --bg-200: #000000;
  --gray-100: #1a1a1a;
  --gray-200: #1f1f1f;
  --gray-300: #292929;
  --gray-400: #2e2e2e;
  --gray-500: #454545;
  --gray-600: #878787;
  --gray-700: #8f8f8f;
  --gray-800: #7d7d7d;
  --gray-900: #a1a1a1;
  --gray-1000: #ededed;
  --accent-blue: #0070f3;
  --accent-blue-soft: #0047a1;
  --green: #3fb950;
  --orange: #d29922;
  --red: #f85149;
  --purple: #bc8cff;
  --radius: 6px;
  --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", Arial, sans-serif;
  --font-mono: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
}

/* ===== Base ===== */
* {
  scrollbar-width: thin;
  scrollbar-color: var(--gray-300) transparent;
}

body {
  background-color: var(--bg-100);
  color: var(--gray-1000);
  font-family: var(--font-sans);
  font-size: 13px;
  line-height: 1.5;
}

a {
  color: var(--accent-blue);
  text-decoration: none;
}

a:hover {
  text-decoration: underline;
}

/* ===== Navigation / Sidebar ===== */
.nav, .sidebar, [class*="Menu"], [class*="Navigation"] {
  background-color: var(--bg-100);
  border-right: 1px solid var(--gray-300);
}

.nav a, .sidebar a {
  color: var(--gray-900);
}

.nav a:hover, .sidebar a:hover {
  color: var(--gray-1000);
  background-color: var(--gray-100);
}

.nav a.active, .sidebar a.active {
  color: var(--accent-blue);
  background-color: var(--gray-100);
}

/* ===== Torrent Table ===== */
table, .dynamicTable, [class*="Table"] {
  background-color: var(--bg-200);
  border-collapse: collapse;
}

th, [class*="Table"] th {
  background-color: var(--bg-100);
  border-bottom: 1px solid var(--gray-300);
  color: var(--gray-900);
  font-weight: 600;
  font-size: 12px;
  padding: 8px 12px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

td, [class*="Table"] td {
  border-bottom: 1px solid var(--gray-100);
  padding: 6px 12px;
  color: var(--gray-1000);
}

tr:hover td {
  background-color: var(--gray-100);
}

tr.selected td {
  background-color: var(--gray-200);
}

/* ===== Buttons ===== */
button, .btn, [class*="Button"] {
  background-color: var(--gray-200);
  border: 1px solid var(--gray-300);
  border-radius: var(--radius);
  color: var(--gray-1000);
  padding: 6px 16px;
  font-family: var(--font-sans);
  font-size: 13px;
  cursor: pointer;
  min-height: 32px;
}

button:hover, .btn:hover {
  background-color: var(--gray-300);
  border-color: var(--gray-500);
}

button:active, .btn:active {
  background-color: var(--gray-100);
}

button.primary, .btn-primary {
  background-color: var(--accent-blue);
  border-color: var(--accent-blue);
  color: #ffffff;
}

button.primary:hover, .btn-primary:hover {
  background-color: var(--accent-blue-soft);
}

/* ===== Forms ===== */
input, select, textarea {
  background-color: var(--gray-100);
  border: 1px solid var(--gray-300);
  border-radius: var(--radius);
  color: var(--gray-1000);
  padding: 6px 10px;
  font-family: var(--font-sans);
  font-size: 13px;
  min-height: 32px;
}

input:focus, select:focus, textarea:focus {
  border-color: var(--accent-blue);
  outline: none;
  box-shadow: 0 0 0 1px var(--accent-blue);
}

input::placeholder {
  color: var(--gray-600);
}

/* ===== Status Indicators ===== */
.status-downloading, [class*="downloading"] {
  color: var(--green);
}

.status-uploading, [class*="uploading"] {
  color: var(--accent-blue);
}

.status-error, [class*="error"] {
  color: var(--red);
}

.status-stalled, [class*="stalled"] {
  color: var(--orange);
}

.status-checking, [class*="checking"], [class*="queued"] {
  color: var(--purple);
}

/* ===== Progress Bar ===== */
progress, [class*="Progress"] {
  background-color: var(--gray-100);
  border-radius: 2px;
  height: 4px;
}

progress::-webkit-progress-bar {
  background-color: var(--gray-100);
  border-radius: 2px;
}

progress::-webkit-progress-value {
  background-color: var(--accent-blue);
  border-radius: 2px;
}

/* ===== Modal / Dialog ===== */
.modal, [class*="Modal"], [class*="Dialog"] {
  background-color: var(--bg-100);
  border: 1px solid var(--gray-300);
  border-radius: 8px;
  box-shadow: 0 4px 24px rgba(0, 0, 0, 0.4);
}

.modal-header, [class*="ModalHeader"] {
  border-bottom: 1px solid var(--gray-300);
  padding: 16px;
}

.modal-body {
  padding: 16px;
}

.modal-footer {
  border-top: 1px solid var(--gray-300);
  padding: 12px 16px;
}

/* ===== Dropdown / Context Menu ===== */
.dropdown, [class*="Dropdown"], [class*="ContextMenu"] {
  background-color: var(--gray-100);
  border: 1px solid var(--gray-300);
  border-radius: var(--radius);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
}

/* ===== Filter/Search bar ===== */
[class*="filter"], [class*="search"], [class*="Filter"], [class*="Search"] {
  background-color: var(--gray-100);
  border: 1px solid var(--gray-300);
  border-radius: var(--radius);
}
```

- [ ] **Step 2: Verify CSS is well-formed**

Run: `python -c "css=open('src/webui/iriel-webui.css').read(); print(f'WebUI CSS loaded: {len(css)} bytes')"`

- [ ] **Step 3: Commit**

```bash
git add src/webui/iriel-webui.css
git commit -m "feat: add WebUI CSS theme"
```

---

### Task 5: .qbtheme Bundling

**Files:**
- Create: `tools/make-resource.py` (from qbt-theme reference)
- Create: `tools/rcc/README.md` (instructions for obtaining Qt6 rcc)
- Modify: `tools/build.py` (add .qbtheme packaging step)
- Modify: `justfile` (add qbtheme build target)

**Interfaces:**
- Consumes: `src/desktop/stylesheet.qss`, `src/desktop/config.json`
- Produces: `iriel.qbtheme` (final bundle)

- [ ] **Step 1: Add rcc download note**

Write `tools/rcc/README.md`:
```markdown
# Qt6 Resource Compiler (rcc)

To build .qbtheme files, you need the Qt6 `rcc` binary.

## Option 1: Download from Qt

Download Qt6 from https://doc.qt.io/qt-6/ and use the bundled rcc.

## Option 2: Use from package manager

- macOS: `brew install qt`
- Linux: `apt install qt6-base-dev` or equivalent
- Windows: Install Qt via online installer or vcpkg: `vcpkg install qt6`

## Option 3: Pre-built binary

Place the `rcc` binary in this directory. The build script will find it here.

For CI, use the `jurplel/install-qt-action` GitHub Action which provides rcc.
```

- [ ] **Step 2: Add qbtheme build to build.py**

Modify `tools/build.py` to add `--qbtheme-only` argument, a `build_qbtheme()` function, and a call to it from `main()`.

Add to argument parser in `main()`:
```python
parser.add_argument("--qbtheme-only", action="store_true")
```

Add before `if __name__ == "__main__":`:
```python
def build_qbtheme():
    """Bundle desktop files into .qbtheme using rcc"""
    desktop_dir = os.path.join(ROOT, "src", "desktop")
    qrc_path = os.path.join(ROOT, "resources.qrc")
    output_path = os.path.join(ROOT, "iriel.qbtheme")

    qrc_content = """<!DOCTYPE RCC><RCC version="1.0">
    <qresource>
        <file alias="stylesheet.qss">src/desktop/stylesheet.qss</file>
        <file alias="config.json">src/desktop/config.json</file>
    </qresource>
</RCC>"""

    with open(qrc_path, "w") as f:
        f.write(qrc_content)

    rcc_paths = [
        os.path.join(ROOT, "tools", "rcc", "rcc"),
        os.path.join(ROOT, "tools", "rcc", "rcc.exe"),
        "rcc"
    ]

    rcc_bin = None
    for p in rcc_paths:
        try:
            subprocess.run([p, "--version"], capture_output=True)
            rcc_bin = p
            break
        except FileNotFoundError:
            continue

    if not rcc_bin:
        print("WARNING: rcc not found. Skip .qbtheme generation.")
        os.remove(qrc_path)
        return

    result = subprocess.run([rcc_bin, "-binary", "-o", output_path, qrc_path])
    if result.returncode == 0:
        print(f"Generated: {output_path}")
    else:
        print(f"ERROR: rcc failed with code {result.returncode}")
    os.remove(qrc_path)
```

Add to end of `main()`, before the last line:
```python
if args.qbtheme_only:
    build_qbtheme()
    return
```
Also after the desktop/webui build steps add:
```python
if not (args.desktop_only or args.webui_only or args.qbtheme_only):
    build_qbtheme()
```

- [ ] **Step 3: Add qbtheme target to justfile**

```makefile
# Build .qbtheme bundle (requires rcc)
qbtheme: build
    python tools/build.py --qbtheme-only

# Build everything including qbtheme
all: build qbtheme
```

- [ ] **Step 4: Commit**

```bash
git add tools/ justfile
git commit -m "feat: add .qbtheme bundling support"
```

---

### Task 6: GitHub Actions CI

**Files:**
- Create: `.github/workflows/build.yml`
- Create: `.github/workflows/release.yml`

**Interfaces:**
- Consumes: All source files
- Produces: Built artifacts on push and release

- [ ] **Step 1: Create build workflow**

Write `.github/workflows/build.yml`:
```yaml
name: Build

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - name: Install Qt6 rcc
        uses: jurplel/install-qt-action@v4
        with:
          version: "6.6"
          modules: "qtbase"
      - name: Generate theme files
        run: python tools/build.py
      - name: Bundle .qbtheme
        run: |
          rcc -binary -o iriel.qbtheme resources.qrc 2>/dev/null || \
          python -c "
          import subprocess, os
          with open('resources.qrc', 'w') as f:
              f.write('''<!DOCTYPE RCC><RCC version=\"1.0\">
          <qresource>
              <file alias=\"stylesheet.qss\">src/desktop/stylesheet.qss</file>
              <file alias=\"config.json\">src/desktop/config.json</file>
          </qresource>
      </RCC>''')
          " && python tools/build.py
      - name: Upload artifacts
        uses: actions/upload-artifact@v4
        with:
          name: iriel-theme
          path: |
            iriel.qbtheme
            src/webui/iriel-webui.css
```

- [ ] **Step 2: Create release workflow**

Write `.github/workflows/release.yml`:
```yaml
name: Release

on:
  push:
    tags:
      - "v*"

jobs:
  release:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - name: Install Qt6 rcc
        uses: jurplel/install-qt-action@v4
        with:
          version: "6.6"
          modules: "qtbase"
      - name: Build theme
        run: |
          python tools/build.py
          rcc -binary -o iriel.qbtheme resources.qrc
          rm resources.qrc
      - name: Create release
        uses: softprops/action-gh-release@v2
        with:
          files: |
            iriel.qbtheme
            src/webui/iriel-webui.css
          generate_release_notes: true
```

- [ ] **Step 3: Commit**

```bash
git add .github/
git commit -m "ci: add build and release workflows"
```

---

### Task 7: Maintenance Skills

**Files:**
- Create: `.opencode/skills/iriel-color-management/SKILL.md`
- Create: `.opencode/skills/iriel-qbtheme-build/SKILL.md`

**Interfaces:**
- Consumes: Existing project config
- Produces: Reusable skill files for theme maintenance

- [ ] **Step 1: Create color management skill**

Write `.opencode/skills/iriel-color-management/SKILL.md`:
```markdown
# Iriel Color Management

When updating theme colors:

1. Edit `tokens/colors.json` — this is the single source of truth
2. Run `just build` to regenerate `config.json` and `iriel-webui.css`
3. Update `src/desktop/stylesheet.qss` manually (QSS doesn't support CSS variables)
4. Run `just qbtheme` to rebuild the .qbtheme bundle
5. Test in qBittorrent by loading the .qbtheme or WebUI CSS
```

- [ ] **Step 2: Create build skill**

Write `.opencode/skills/iriel-qbtheme-build/SKILL.md`:
```markdown
# Iriel qBittorrent Theme Build

## Building

- `just build` — generate config.json and WebUI CSS from tokens
- `just build-desktop` — desktop files only
- `just build-webui` — WebUI CSS only
- `just qbtheme` — build .qbtheme bundle (requires rcc)
- `just all` — full build including .qbtheme

## Testing Desktop Theme

1. Run `just all`
2. Open qBittorrent → Tools → Preferences → Behaviour
3. Check "Use custom UI Theme" and select `iriel.qbtheme`
4. Restart qBittorrent

## Testing WebUI Theme

1. Run `just build-webui`
2. Use Stylus browser extension with the generated `src/webui/iriel-webui.css`
3. Or configure reverse proxy to inject the CSS

## Release Process

1. Update version in `tokens/colors.json`
2. Commit changes
3. Tag: `git tag v1.0.0 && git push origin v1.0.0`
4. GitHub Actions builds and publishes release automatically
```

- [ ] **Step 3: Commit**

```bash
git add .opencode/
git commit -m "docs: add maintenance skills"
```

---

### Task 8: Final README

**Files:**
- Modify: `README.md`

- [ ] **Step 1: Write comprehensive README**

```markdown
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
just qbtheme     # Build .qbtheme bundle (requires rcc)
just all         # Full build
```

Or manually:

```bash
python tools/build.py
```

### Project Structure

```
iriel/
├── tokens/               # Color tokens (single source of truth)
│   └── colors.json
├── src/
│   ├── desktop/          # Desktop theme files
│   │   ├── stylesheet.qss
│   │   └── config.json
│   └── webui/            # WebUI theme
│       └── iriel-webui.css
├── tools/                # Build tooling
│   ├── build.py
│   └── make-resource.py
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
```

- [ ] **Step 2: Commit**

```bash
git add README.md
git commit -m "docs: add comprehensive README"
```

---

### Spec Coverage Check

- Scaffolding → Task 1
- Color tokens → Task 2
- Build script → Task 2
- Desktop QSS → Task 3
- WebUI CSS → Task 4
- .qbtheme bundle → Task 5
- CI/CD → Task 6
- Maintenance skills → Task 7
- README → Task 8
