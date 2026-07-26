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

/* ===== Icons ===== */
.icon {{
  display: inline-block;
  width: 16px;
  height: 16px;
  background-size: contain;
  background-repeat: no-repeat;
  background-position: center;
  vertical-align: middle;
}}

.icon-download {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cpath d='M12 6v12M8 10l4 4 4-4'/%3E%3C/svg%3E"); }}
.icon-upload {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cpath d='M12 18V6M8 10l4-4 4 4'/%3E%3C/svg%3E"); }}
.icon-pause {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Crect x='9' y='4' width='3' height='16' rx='1'/%3E%3Crect x='15' y='4' width='3' height='16' rx='1'/%3E%3C/svg%3E"); }}
.icon-play {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpolygon points='5,3 19,12 5,21'/%3E%3C/svg%3E"); }}
.icon-stop {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Crect x='4' y='4' width='16' height='16' rx='2'/%3E%3C/svg%3E"); }}
.icon-trash {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M3 6h18M19 6v14a2 2 0 01-2 2H7a2 2 0 01-2-2V6M8 6V4a2 2 0 012-2h4a2 2 0 012 2v2'/%3E%3C/svg%3E"); }}
.icon-plus {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cpath d='M12 8v8M8 12h8'/%3E%3C/svg%3E"); }}
.icon-settings {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='3'/%3E%3Cpath d='M19.4 15a1.65 1.65 0 00.33 1.82l.06.06a2 2 0 010 2.83 2 2 0 01-2.83 0l-.06-.06a1.65 1.65 0 00-1.82-.33 1.65 1.65 0 00-1 1.51V21a2 2 0 01-4 0v-.09A1.65 1.65 0 009 19.4a1.65 1.65 0 00-1.82.33l-.06.06a2 2 0 01-2.83 0 2 2 0 010-2.83l.06-.06A1.65 1.65 0 004.68 15a1.65 1.65 0 00-1.51-1H3a2 2 0 010-4h.09A1.65 1.65 0 004.6 9a1.65 1.65 0 00-.33-1.82l-.06-.06a2 2 0 012.83-2.83l.06.06A1.65 1.65 0 009 4.68a1.65 1.65 0 001-1.51V3a2 2 0 014 0v.09a1.65 1.65 0 001 1.51 1.65 1.65 0 001.82-.33l.06-.06a2 2 0 012.83 2.83l-.06.06A1.65 1.65 0 0019.4 9a1.65 1.65 0 001.51 1H21a2 2 0 010 4h-.09a1.65 1.65 0 00-1.51 1z'/%3E%3C/svg%3E"); }}
.icon-search {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='11' cy='11' r='8'/%3E%3Cpath d='M21 21l-4.35-4.35'/%3E%3C/svg%3E"); }}
.icon-filter {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpolygon points='22 3 2 3 10 12.46 10 19 14 21 14 12.46 22 3'/%3E%3C/svg%3E"); }}
.icon-check {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cpath d='M9 12l2 2 4-4'/%3E%3C/svg%3E"); }}
.icon-x {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cpath d='M15 9l-6 6M9 9l6 6'/%3E%3C/svg%3E"); }}
.icon-alert {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cline x1='12' y1='8' x2='12' y2='12'/%3E%3Cline x1='12' y1='16' x2='12.01' y2='16'/%3E%3C/svg%3E"); }}
.icon-info {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cline x1='12' y1='16' x2='12' y2='12'/%3E%3Cline x1='12' y1='8' x2='12.01' y2='8'/%3E%3C/svg%3E"); }}
.icon-folder {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M22 19a2 2 0 01-2 2H4a2 2 0 01-2-2V5a2 2 0 012-2h5l2 3h9a2 2 0 012 2z'/%3E%3C/svg%3E"); }}
.icon-tag {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M20.59 13.41l-7.17 7.17a2 2 0 01-2.83 0L2 12V2h10l8.59 8.59a2 2 0 010 2.82z'/%3E%3Cline x1='7' y1='7' x2='7.01' y2='7'/%3E%3C/svg%3E"); }}
.icon-menu {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cline x1='3' y1='12' x2='21' y2='12'/%3E%3Cline x1='3' y1='6' x2='21' y2='6'/%3E%3Cline x1='3' y1='18' x2='21' y2='18'/%3E%3C/svg%3E"); }}
.icon-sun {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='5'/%3E%3Cline x1='12' y1='1' x2='12' y2='3'/%3E%3Cline x1='12' y1='21' x2='12' y2='23'/%3E%3Cline x1='4.22' y1='4.22' x2='5.64' y2='5.64'/%3E%3Cline x1='18.36' y1='18.36' x2='19.78' y2='19.78'/%3E%3Cline x1='1' y1='12' x2='3' y2='12'/%3E%3Cline x1='21' y1='12' x2='23' y2='12'/%3E%3Cline x1='4.22' y1='19.78' x2='5.64' y2='18.36'/%3E%3Cline x1='18.36' y1='5.64' x2='19.78' y2='4.22'/%3E%3C/svg%3E"); }}
.icon-moon {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M21 12.79A9 9 0 1111.21 3 7 7 0 0021 12.79z'/%3E%3C/svg%3E"); }}
.icon-maximize {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M8 3H5a2 2 0 00-2 2v3m18 0V5a2 2 0 00-2-2h-3m0 18h3a2 2 0 002-2v-3M3 16v3a2 2 0 002 2h3'/%3E%3C/svg%3E"); }}
.icon-minimize {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M8 3v3a2 2 0 002 2h3M3 8H5a2 2 0 002-2V5m18 0v3a2 2 0 01-2 2h-3M3 16v3a2 2 0 002 2h3'/%3E%3C/svg%3E"); }}
.icon-close {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Cline x1='18' y1='6' x2='6' y2='18'/%3E%3Cline x1='6' y1='6' x2='18' y2='18'/%3E%3C/svg%3E"); }}
.icon-ok {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cpath d='M16 10l-4 4-2-2'/%3E%3C/svg%3E"); }}
.icon-cancel {{ background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='currentColor' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='10'/%3E%3Cline x1='15' y1='9' x2='9' y2='15'/%3E%3Cline x1='9' y1='9' x2='15' y2='15'/%3E%3C/svg%3E"); }}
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
