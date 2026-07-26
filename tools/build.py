#!/usr/bin/env python3
"""Build script for Iriel theme — reads tokens/colors.json and generates:
   - src/desktop/config.json (Qt palette mapping)
   - src/webui/iriel-webui.css (WebUI theme CSS)
"""

import json
import os
import argparse
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_tokens():
    with open(os.path.join(ROOT, "tokens", "colors.json")) as f:
        return json.load(f)

def resolve_accent(tokens, variant):
    variants = tokens.get("variants", {})
    if variant in variants:
        return variants[variant]["accent"]
    return tokens["palette"]["accent"]

def generate_config_json(tokens, variant=None):
    p = tokens["palette"]
    accent = resolve_accent(tokens, variant) if variant else p["accent"]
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
            "Palette.Highlight": accent["blue"],
            "Palette.HighlightedText": "#ffffff",
            "Palette.Button": p["gray"]["200"],
            "Palette.ButtonText": p["gray"]["1000"],
            "Palette.Link": accent["blue"],
            "Palette.LinkVisited": accent["blueSoft"],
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
            "Log.Info": accent["blue"],
            "Log.Warning": p["semantic"]["orange"],
            "Log.Critical": p["semantic"]["red"],
            "Log.Time": p["gray"]["600"],
            "TransferList.Downloading": p["semantic"]["green"],
            "TransferList.StalledDownloading": p["semantic"]["orange"],
            "TransferList.Uploading": accent["blue"],
            "TransferList.StalledUploading": p["gray"]["600"],
            "TransferList.PausedDownloading": p["semantic"]["orange"],
            "TransferList.PausedUploading": p["gray"]["700"],
            "TransferList.Error": p["semantic"]["red"],
            "TransferList.CheckingDownloading": p["semantic"]["purple"],
            "TransferList.CheckingUploading": p["semantic"]["purple"],
            "TransferList.QueuedDownloading": p["semantic"]["purple"],
            "TransferList.QueuedUploading": p["semantic"]["purple"],
            "TransferList.MissingFiles": p["semantic"]["red"],
            "TransferList.Moving": accent["blue"],
            "TransferList.ForcedDownloading": p["semantic"]["green"],
            "TransferList.ForcedUploading": accent["blue"],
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

def generate_webui_css(tokens, variant=None):
    p = tokens["palette"]
    accent = resolve_accent(tokens, variant) if variant else p["accent"]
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
  --accent-blue: {accent['blue']};
  --accent-blue-soft: {accent['blueSoft']};
  --green: {p['semantic']['green']};
  --orange: {p['semantic']['orange']};
  --red: {p['semantic']['red']};
  --purple: {p['semantic']['purple']};
  --radius: 6px;
  --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", Arial, sans-serif;
  --font-mono: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
}}

/* ===== Base ===== */
* {{
  scrollbar-width: thin;
  scrollbar-color: var(--gray-300) transparent;
}}

body {{
  background-color: var(--bg-100);
  color: var(--gray-1000);
  font-family: var(--font-sans);
  font-size: 13px;
  line-height: 1.5;
}}

a {{
  color: var(--accent-blue);
  text-decoration: none;
}}

a:hover {{
  text-decoration: underline;
}}

/* ===== Navigation / Sidebar ===== */
.nav, .sidebar, [class*="Menu"], [class*="Navigation"] {{
  background-color: var(--bg-100);
  border-right: 1px solid var(--gray-300);
}}

.nav a, .sidebar a {{
  color: var(--gray-900);
}}

.nav a:hover, .sidebar a:hover {{
  color: var(--gray-1000);
  background-color: var(--gray-100);
}}

.nav a.active, .sidebar a.active {{
  color: var(--accent-blue);
  background-color: var(--gray-100);
}}

/* ===== Torrent Table ===== */
table, .dynamicTable, [class*="Table"] {{
  background-color: var(--bg-200);
  border-collapse: collapse;
}}

th, [class*="Table"] th {{
  background-color: var(--bg-100);
  border-bottom: 1px solid var(--gray-300);
  color: var(--gray-900);
  font-weight: 600;
  font-size: 12px;
  padding: 8px 12px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}}

td, [class*="Table"] td {{
  border-bottom: 1px solid var(--gray-100);
  padding: 6px 12px;
  color: var(--gray-1000);
}}

tr:hover td {{
  background-color: var(--gray-100);
}}

tr.selected td {{
  background-color: var(--gray-200);
}}

/* ===== Buttons ===== */
button, .btn, [class*="Button"] {{
  background-color: var(--gray-200);
  border: 1px solid var(--gray-300);
  border-radius: var(--radius);
  color: var(--gray-1000);
  padding: 6px 16px;
  font-family: var(--font-sans);
  font-size: 13px;
  cursor: pointer;
  min-height: 32px;
}}

button:hover, .btn:hover {{
  background-color: var(--gray-300);
  border-color: var(--gray-500);
}}

button:active, .btn:active {{
  background-color: var(--gray-100);
}}

button.primary, .btn-primary {{
  background-color: var(--accent-blue);
  border-color: var(--accent-blue);
  color: #ffffff;
}}

button.primary:hover, .btn-primary:hover {{
  background-color: var(--accent-blue-soft);
}}

/* ===== Forms ===== */
input, select, textarea {{
  background-color: var(--gray-100);
  border: 1px solid var(--gray-300);
  border-radius: var(--radius);
  color: var(--gray-1000);
  padding: 6px 10px;
  font-family: var(--font-sans);
  font-size: 13px;
  min-height: 32px;
}}

input:focus, select:focus, textarea:focus {{
  border-color: var(--accent-blue);
  outline: none;
  box-shadow: 0 0 0 1px var(--accent-blue);
}}

input::placeholder {{
  color: var(--gray-600);
}}

/* ===== Status Indicators ===== */
.status-downloading, [class*="downloading"] {{
  color: var(--green);
}}

.status-uploading, [class*="uploading"] {{
  color: var(--accent-blue);
}}

.status-error, [class*="error"] {{
  color: var(--red);
}}

.status-stalled, [class*="stalled"] {{
  color: var(--orange);
}}

.status-checking, [class*="checking"], [class*="queued"] {{
  color: var(--purple);
}}

/* ===== Progress Bar ===== */
progress, [class*="Progress"] {{
  background-color: var(--gray-100);
  border-radius: 2px;
  height: 4px;
}}

progress::-webkit-progress-bar {{
  background-color: var(--gray-100);
  border-radius: 2px;
}}

progress::-webkit-progress-value {{
  background-color: var(--accent-blue);
  border-radius: 2px;
}}

/* ===== Modal / Dialog ===== */
.modal, [class*="Modal"], [class*="Dialog"] {{
  background-color: var(--bg-100);
  border: 1px solid var(--gray-300);
  border-radius: 8px;
  box-shadow: 0 4px 24px rgba(0, 0, 0, 0.4);
}}

.modal-header, [class*="ModalHeader"] {{
  border-bottom: 1px solid var(--gray-300);
  padding: 16px;
}}

.modal-body {{
  padding: 16px;
}}

.modal-footer {{
  border-top: 1px solid var(--gray-300);
  padding: 12px 16px;
}}

/* ===== Dropdown / Context Menu ===== */
.dropdown, [class*="Dropdown"], [class*="ContextMenu"] {{
  background-color: var(--gray-100);
  border: 1px solid var(--gray-300);
  border-radius: var(--radius);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
}}

/* ===== Filter/Search bar ===== */
[class*="filter"], [class*="search"], [class*="Filter"], [class*="Search"] {{
  background-color: var(--gray-100);
  border: 1px solid var(--gray-300);
  border-radius: var(--radius);
}}
"""
    out_dir = os.path.join(ROOT, "src", "webui")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "iriel-webui.css")
    with open(out_path, "w") as f:
        f.write(css)
    print(f"Generated: {out_path}")

def build_qbtheme():
    """Bundle desktop files into .qbtheme using rcc"""
    qrc_path = os.path.join(ROOT, "resources.qrc")
    output_path = os.path.join(ROOT, "iriel.qbtheme")

    icons_dir = os.path.join(ROOT, "src", "desktop", "icons")
    icon_files = ""
    if os.path.isdir(icons_dir):
        for f in sorted(os.listdir(icons_dir)):
            if f.endswith(".svg"):
                icon_files += f'        <file alias="icons/{f}">src/desktop/icons/{f}</file>\n'

    qrc_content = f"""<!DOCTYPE RCC><RCC version="1.0">
    <qresource>
        <file alias="stylesheet.qss">src/desktop/stylesheet.qss</file>
        <file alias="config.json">src/desktop/config.json</file>
{icon_files}    </qresource>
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
        os.remove(qrc_path)
    else:
        print(f"ERROR: rcc failed with code {result.returncode}")
        os.remove(qrc_path)

def main():
    parser = argparse.ArgumentParser(description="Build Iriel theme")
    parser.add_argument("--desktop-only", action="store_true")
    parser.add_argument("--webui-only", action="store_true")
    parser.add_argument("--qbtheme-only", action="store_true")
    parser.add_argument("--variant", type=str, default=None, help="Accent color variant (blue, green, purple, orange, red)")
    args = parser.parse_args()

    tokens = load_tokens()
    print(f"Building Iriel v{tokens['version']} — {tokens['description']}")

    if args.qbtheme_only:
        build_qbtheme()
        return

    if not args.webui_only:
        generate_config_json(tokens, args.variant)
    if not args.desktop_only:
        generate_webui_css(tokens, args.variant)

    if not (args.desktop_only or args.webui_only or args.qbtheme_only):
        build_qbtheme()

    print("Build complete.")

if __name__ == "__main__":
    main()
