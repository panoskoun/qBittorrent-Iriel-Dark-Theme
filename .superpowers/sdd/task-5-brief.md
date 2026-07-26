### Task 5: .qbtheme Bundling

**Files:**
- Modify: `tools/rcc/README.md` (replace with comprehensive instructions)
- Modify: `tools/build.py` (add `--qbtheme-only` argument, `build_qbtheme()` function, and update `main()`)
- Modify: `justfile` (add qbtheme and all targets)

**Interfaces:**
- Consumes: `src/desktop/stylesheet.qss`, `src/desktop/config.json`
- Produces: `iriel.qbtheme` (final bundle) — only if rcc is available

- [ ] **Step 1: Replace tools/rcc/README.md**

Write:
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

- [ ] **Step 2: Modify tools/build.py**

Two changes:

**a) Add `--qbtheme-only` to argument parser:**

Find the `main()` function and add the new argument after existing ones:
```python
    parser.add_argument("--qbtheme-only", action="store_true")
```

**b) Add `build_qbtheme()` function before `main()`:**

Add this function before `def main()`:
```python
def build_qbtheme():
    """Bundle desktop files into .qbtheme using rcc"""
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

**c) Update `main()`:**

Add these lines to the body of `main()`:
- At the top of the body (after `args = parser.parse_args()`), add the `--qbtheme-only` early return:
```python
    if args.qbtheme_only:
        build_qbtheme()
        return
```

- At the end of the body (before `print("Build complete.")`), add:
```python
    if not (args.desktop_only or args.webui_only or args.qbtheme_only):
        build_qbtheme()
```

The full `main()` should look like:
```python
def main():
    parser = argparse.ArgumentParser(description="Build Iriel theme")
    parser.add_argument("--desktop-only", action="store_true")
    parser.add_argument("--webui-only", action="store_true")
    parser.add_argument("--qbtheme-only", action="store_true")
    args = parser.parse_args()

    tokens = load_tokens()
    print(f"Building Iriel v{tokens['version']} — {tokens['description']}")

    if args.qbtheme_only:
        build_qbtheme()
        return

    if not args.webui_only:
        generate_config_json(tokens)
    if not args.desktop_only:
        generate_webui_css(tokens)

    if not (args.desktop_only or args.webui_only or args.qbtheme_only):
        build_qbtheme()

    print("Build complete.")
```

- [ ] **Step 3: Modify justfile**

Add to the end of `justfile`:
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
