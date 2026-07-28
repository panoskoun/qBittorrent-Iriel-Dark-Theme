#!/usr/bin/env python3
"""Build script for Iriel theme — reads tokens/colors.json and generates:
   - src/desktop/config.json (Qt palette mapping)
   - src/webui/iriel-webui.css (WebUI theme CSS)
"""

import json
import os
import argparse
import glob as _glob
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_tokens():
    path = os.path.join(ROOT, "tokens", "colors.json")
    if not os.path.exists(path):
        print(f"ERROR: tokens file not found: {path}")
        sys.exit(1)
    try:
        with open(path) as f:
            return json.load(f)
    except json.JSONDecodeError as e:
        print(f"ERROR: invalid JSON in tokens file: {e}")
        sys.exit(1)


def generate_config_json(tokens):
    p = tokens["palette"]
    accent = p["accent"]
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
            "TransferList.CheckingResumeData": p["semantic"]["purple"],
            "PiecesBar.Border": "#050505",
            "PiecesBar.Piece": "#0070f3",
            "PiecesBar.PartialPiece": "#2a5a8f",
            "PiecesBar.MissingPiece": "#121212",
            "ProgressBar": "#0070f3"
        }
    }

    out_dir = os.path.join(ROOT, "dist")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "config.json")
    with open(out_path, "w") as f:
        json.dump(config, f, indent=2)
    print(f"Generated: {out_path}")


def generate_webui_css(tokens):
    p = tokens["palette"]
    accent = p["accent"]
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
  --radius: 0;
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
  height: 6px;
}}

progress::-webkit-progress-bar {{
  background-color: var(--gray-100);
}}

progress::-webkit-progress-value {{
  background-color: var(--accent-blue);
}}

/* ===== Modal / Dialog ===== */
.modal, [class*="Modal"], [class*="Dialog"] {{
  background-color: var(--bg-100);
  border: 1px solid var(--gray-300);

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
    out_dir = os.path.join(ROOT, "dist")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "iriel-webui.css")
    with open(out_path, "w") as f:
        f.write(css)
    print(f"Generated: {out_path}")


def _find_rcc():
    def _try(path):
        try:
            return subprocess.run([path, "--version"], capture_output=True).returncode == 0
        except (FileNotFoundError, OSError):
            return False

    # Bundled alongside this script
    for name in ["rcc.exe", "rcc"]:
        path = os.path.join(ROOT, "tools", "rcc", name)
        if os.path.isfile(path) and _try(path):
            return path
    # PATH
    for name in ["rcc", "rcc.exe"]:
        path = shutil.which(name)
        if path and _try(path):
            return path
    # Common Qt installation directories
    for qt_root in filter(None, [os.environ.get("Qt6_DIR", ""), "C:\\Qt6", "C:\\Qt"]):
        if os.path.isdir(qt_root):
            for path in _glob.glob(os.path.join(qt_root, "*", "*", "bin", "rcc*")):
                if os.path.isfile(path) and _try(path):
                    return path
    return None


def build_qbtheme():
    base_dir = os.path.join(ROOT, "src", "desktop")
    style = os.path.join(base_dir, "stylesheet.qss")
    icons_dir = os.path.join(base_dir, "icons")
    config_file = os.path.join(ROOT, "dist", "config.json")
    output = os.path.join(ROOT, "dist", "iriel.qbtheme")

    for path, label in [(style, "stylesheet"), (config_file, "config.json"), (icons_dir, "icons directory")]:
        if not os.path.exists(path):
            print(f"ERROR: {label} not found: {path}")
            return 1

    rcc_path = _find_rcc()
    cmd = [
        sys.executable,
        os.path.join(ROOT, "tools", "make-resource.py"),
        "-output", output,
        "-style", "stylesheet.qss",
        "-base-dir", base_dir,
        "-icons-dir", icons_dir,
        "-config", config_file,
    ]
    if rcc_path:
        cmd += ["-rcc-path", rcc_path]
    result = subprocess.run(cmd)
    if result.returncode == 0:
        print(f"Generated: {output}")
    else:
        print(f"ERROR: rcc failed with code {result.returncode}")
    return result.returncode


def main():
    parser = argparse.ArgumentParser(description="Build script for Iriel theme")
    parser.add_argument("--qbtheme-only", action="store_true", help="Build config, CSS, and .qbtheme bundle")
    parser.add_argument("--desktop-only", action="store_true", help="Build only desktop config.json")
    parser.add_argument("--webui-only", action="store_true", help="Build only WebUI CSS")
    args = parser.parse_args()

    tokens = load_tokens()
    name = tokens.get("name", "Iriel")
    version = tokens.get("version", "0.0.0")
    print(f"Building {name} v{version}")

    rc = 0
    if args.qbtheme_only:
        generate_config_json(tokens)
        generate_webui_css(tokens)
        rc = build_qbtheme()
    elif args.desktop_only:
        generate_config_json(tokens)
    elif args.webui_only:
        generate_webui_css(tokens)
    else:
        generate_config_json(tokens)
        generate_webui_css(tokens)

    print("Build complete.")
    sys.exit(rc)


if __name__ == "__main__":
    main()
