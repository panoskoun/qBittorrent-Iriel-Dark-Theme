"""Fix all SVG icons: replace currentColor with hardcoded semantic colors."""

import os
import re

ICONS_DIR = os.path.join(os.path.dirname(__file__), '..', 'src', 'desktop', 'icons')

# Semantic color mapping for each icon
COLOR_MAP = {
    'checked-completed': '#3fb950',   # green - complete
    'connected': '#3fb950',           # green - connected
    'disconnected': '#8b949e',        # gray - disconnected
    'downloading': '#3fb950',         # green - active download
    'error': '#f85149',               # red - error
    'firewalled': '#f85149',          # red - firewalled
    'loading': '#0070f3',             # blue - loading/accent
    'pause-session': '#8b949e',       # gray - pause
    'paused': '#8b949e',              # gray - paused
    'queued': '#58a6ff',              # blue - queued
    'ratio': '#8b949e',              # gray - neutral
    'slow': '#d29922',                # orange - slow
    'slow_off': '#8b949e',            # gray - inactive
    'speedometer': '#8b949e',         # gray - neutral
    'stalledDL': '#d29922',           # orange - stalled
    'stalledUP': '#d29922',           # orange - stalled
    'stopped': '#8b949e',             # gray - stopped
    'task-complete': '#3fb950',       # green - complete
    'task-reject': '#f85149',         # red - reject
    'torrent-start': '#3fb950',       # green - start
    'torrent-start-forced': '#d29922', # orange - forced
    'torrent-stop': '#f59e0b',        # amber - stop
    'tracker-error': '#f85149',       # red - tracker error
    'tracker-warning': '#d29922',     # orange - tracker warning
    'trackerless': '#8b949e',         # gray - no tracker
}

# Also fix any icons that might have hardcoded blue #1e90ff (old qBittorrent default)
# that should use our Geist blue instead
BLUE_FIX_MAP = {
    'configure': '#0070f3',
    'directory': '#0070f3',
    'download': '#0070f3',
    'folder-new': '#0070f3',
    'network-connect': '#0070f3',
}

def fix_file(filename, old_color, new_color, use_stroke=False):
    """Replace old_color with new_color in an SVG file."""
    filepath = os.path.join(ICONS_DIR, filename)
    if not os.path.exists(filepath):
        print(f"  NOT FOUND: {filename}")
        return False

    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    if old_color not in content:
        print(f"  SKIPPED ({old_color} not found): {filename}")
        return False

    content = content.replace(old_color, new_color)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"  FIXED: {filename}  {old_color} -> {new_color}")
    return True


def fix_blue_icons():
    """Replace old qBittorrent default blue (#1e90ff) with Geist blue (#0070f3)."""
    count = 0
    for filename in os.listdir(ICONS_DIR):
        if not filename.endswith('.svg'):
            continue
        filepath = os.path.join(ICONS_DIR, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        if '#1e90ff' in content:
            content = content.replace('#1e90ff', '#0070f3')
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"  BLUE FIX: {filename}  #1e90ff -> #0070f3")
            count += 1
    return count


def main():
    print("=== Fixing currentColor icons ===")
    fixed = 0
    for name, color in COLOR_MAP.items():
        filename = f"{name}.svg"
        filepath = os.path.join(ICONS_DIR, filename)
        if not os.path.exists(filepath):
            print(f"  NOT FOUND: {filename}")
            continue

        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        # Determine if this icon uses fill=currentColor or stroke=currentColor
        if 'fill="currentColor"' in content:
            old = 'fill="currentColor"'
            new = f'fill="{color}"'
        elif 'stroke="currentColor"' in content:
            old = 'stroke="currentColor"'
            new = f'stroke="{color}"'
        else:
            print(f"  SKIPPED (no currentColor): {filename}")
            continue

        content = content.replace(old, new)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"  FIXED: {filename} -> {color}")
        fixed += 1

    print(f"\nFixed {fixed} currentColor icons\n")

    print("=== Fixing old qBittorrent blue (#1e90ff) -> Geist blue (#0070f3) ===")
    blue_fixed = fix_blue_icons()
    print(f"Fixed {blue_fixed} icons with old blue\n")

    print("=== Verification: remaining currentColor ===")
    remaining = 0
    for filename in os.listdir(ICONS_DIR):
        if not filename.endswith('.svg'):
            continue
        filepath = os.path.join(ICONS_DIR, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        if 'currentColor' in content:
            print(f"  REMAINING: {filename}")
            remaining += 1
    print(f"Total icons still using currentColor: {remaining}")


if __name__ == '__main__':
    main()
