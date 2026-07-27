#!/usr/bin/env python3
"""
Resource file generator for qBittorrent themes.

Creates .qbtheme bundles from stylesheet.qss, config.json, and optional
icon files using Qt's Resource Compiler (rcc).

Based on the original from qbt-theme:
https://github.com/jagannatharjun/qbt-theme/blob/master/Builds/make-resource.py
"""

import argparse
import glob
import fnmatch
import os
import subprocess
import sys


def all_files(glob_pattern):
    directory, pattern = os.path.split(glob_pattern)
    results = []
    for root, _, files in os.walk(directory):
        for f in files:
            if fnmatch.fnmatch(f, pattern):
                results.append(os.path.join(root, f))
    return results


def build_qbtheme(output, style, base_dir, icons_dir, config_file, files, dir_prefix, rcc_path=None):
    base_dir = os.path.abspath(base_dir)
    output = os.path.abspath(output)

    if not output.endswith(".qbtheme"):
        output += ".qbtheme"

    if os.path.exists(output):
        print(f"WARNING! {output} already exists. overwriting")

    file_list = []
    for f in all_files(os.path.join(base_dir, "*")):
        file_list.append(f)

    resource_files = []
    for f in file_list:
        alias = os.path.relpath(f, base_dir)
        for pattern in files:
            if fnmatch.fnmatch(alias, pattern):
                resource_files.append((alias, f))
                break

    icon_files = []
    if icons_dir:
        icons_dir = os.path.abspath(icons_dir)
        icon_files = [f for f in glob.glob(os.path.join(icons_dir, "*")) if f.endswith(".svg")]

    qrc_path = os.path.join(base_dir, "resources.qrc")
    with open(qrc_path, "w") as rcc:
        rcc.write('<!DOCTYPE RCC><RCC version="1.0">\n')
        if dir_prefix:
            rcc.write(f'\t<qresource prefix=\'{dir_prefix}\'>\n')
        else:
            rcc.write('\t<qresource>\n')
        for alias, path in resource_files:
            rcc.write(f'\t\t<file alias=\'{alias}\'>{path}</file>\n')
        rcc.write('\t</qresource>\n')
        rcc.write('\t<qresource>\n')
        rcc.write(f'\t\t<file alias=\'stylesheet.qss\'>{os.path.join(base_dir, style)}</file>\n')
        for icon in icon_files:
            rcc.write(f'\t\t<file alias=\'icons/{os.path.split(icon)[1]}\'>{icon}</file>\n')
        if config_file:
            rcc.write(f'\t\t<file alias=\'config.json\'>{config_file}</file>\n')
        rcc.write('\t</qresource>\n')
        rcc.write('</RCC>\n')

    rcc_bin = rcc_path
    if rcc_bin:
        if not os.path.isfile(rcc_bin):
            print(f"WARNING: specified rcc not found: {rcc_bin}")
            rcc_bin = None
    # Check for bundled rcc alongside this script
    if not rcc_bin:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        for name in ["rcc.exe", "rcc"]:
            candidate = os.path.join(script_dir, "rcc", name)
            if os.path.isfile(candidate):
                rcc_bin = candidate
                break
    # Fall back to PATH
    if not rcc_bin:
        for candidate in ["rcc", "rcc.exe"]:
            try:
                result = subprocess.run([candidate, "--version"], capture_output=True)
                if result.returncode == 0:
                    rcc_bin = candidate
                    break
            except FileNotFoundError:
                continue

    if not rcc_bin:
        print("ERROR: rcc not found. Install Qt6 or ensure rcc is in PATH.")
        os.remove(qrc_path)
        return 1

    cmd = [rcc_bin, "-binary", "-o", output, qrc_path]
    result = subprocess.run(cmd)
    os.remove(qrc_path)

    if result.returncode == 0:
        print(f"Generated: {output}")
    else:
        print(f"ERROR: rcc failed with code {result.returncode}")
    return result.returncode


def main():
    parser = argparse.ArgumentParser(description="Build qBittorrent .qbtheme bundle")
    parser.add_argument("-output", type=str, default="iriel.qbtheme", help="Output .qbtheme file")
    parser.add_argument("-style", type=str, default="stylesheet.qss", help="Stylesheet file")
    parser.add_argument("-base-dir", type=str, default=".", dest="baseDir", help="Base directory")
    parser.add_argument("-icons-dir", type=str, dest="iconsDir", default="", help="Icons directory")
    parser.add_argument("-dir-prefix", type=str, default="", dest="dirPrefix", help="Resource prefix")
    parser.add_argument("-config", type=str, dest="configFile", default=None, help="config.json file")
    parser.add_argument("-rcc-path", type=str, dest="rccPath", default=None, help="Path to rcc binary")
    parser.add_argument("-find-files", action="store_true", dest="findFiles", help="Find files referenced in QSS")
    parser.add_argument("files", metavar="files", type=str, nargs="*", default=["*"], help="Files to include")

    args = parser.parse_args()
    sys.exit(build_qbtheme(
        args.output, args.style, args.baseDir, args.iconsDir,
        args.configFile, args.files, args.dirPrefix, args.rccPath
    ))


if __name__ == "__main__":
    main()