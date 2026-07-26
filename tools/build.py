#!/usr/bin/env python3
"""
Iriel theme build script.

Usage:
    python tools/build.py              # Build everything
    python tools/build.py --desktop-only
    python tools/build.py --webui-only
"""

import argparse
import sys


def build_desktop():
    print("[build] Building desktop theme...")
    # TODO: implement in Task 2


def build_webui():
    print("[build] Building WebUI CSS...")
    # TODO: implement in Task 2


def main():
    parser = argparse.ArgumentParser(description="Build the Iriel qBittorrent theme")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--desktop-only", action="store_true", help="Build desktop theme only")
    group.add_argument("--webui-only", action="store_true", help="Build WebUI CSS only")

    args = parser.parse_args()

    if args.desktop_only:
        build_desktop()
    elif args.webui_only:
        build_webui()
    else:
        build_desktop()
        build_webui()

    print("[build] Done.")


if __name__ == "__main__":
    main()
