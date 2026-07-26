### Task 2: Color Tokens & Build Script

**Files:**
- Modify: `tokens/colors.json` (already exists as placeholder — replace with full correct content)
- Modify: `tools/build.py` (already exists as placeholder — replace with the full script from the plan)

**Interfaces:**
- Consumes: Nothing (Design doc's color palette)
- Produces: `tokens/colors.json` (the shared color source), `tools/build.py` (reads tokens, generates outputs)

- [ ] **Step 1: Update tokens/colors.json**

Replace the existing file content with:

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

- [ ] **Step 2: Replace tools/build.py**

Write `tools/build.py` with the full script from the plan (lines 176-316 of the plan file). Key functions:
- `load_tokens()` — reads tokens/colors.json
- `generate_config_json(tokens)` — generates src/desktop/config.json with Qt palette mapping
- `generate_webui_css(tokens)` — generates src/webui/iriel-webui.css with CSS custom properties
- `main()` — CLI with --desktop-only and --webui-only flags

Complete Python code to write:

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
            "Palette.WindowTextDisabled": p["gray"]["600"],
            "Palette.TextDisabled": p["gray"]["600"],
            "Palette.HighlightedTextDisabled": p["gray"]["600"],
            "Palette.ButtonTextDisabled": p["gray"]["600"],
            "Log.Normal": p["gray"]["1000"],
            "Log.Info": p["accent"]["blue"],
            "Log.Warning": p["semantic"]["orange"],
            "Log.Critical": p["semantic"]["red"],
            "Log.Time": p["gray"]["600"],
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

/* TODO: Full WebUI CSS will be added in Task 4 */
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
Expected output:
```
Building Iriel v1.0.0 — Vercel Geist-inspired dark theme for qBittorrent
Generated: C:\...\src\desktop\config.json
Generated: C:\...\src\webui\iriel-webui.css
Build complete.
```

Verify the generated files:
- `src/desktop/config.json` — valid JSON, contains all Qt Palette and TransferList entries
- `src/webui/iriel-webui.css` — valid CSS, contains all CSS custom properties

- [ ] **Step 4: Commit**

```bash
git add -A
git commit -m "feat: add color tokens and build script"
```
