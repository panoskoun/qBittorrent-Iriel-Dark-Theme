# Iriel Geist Refresh Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Update Iriel qBittorrent theme colors (gray-400), typography (Geist font/size hierarchy), and materials (border-radius on backdrop elements).

**Architecture:** Three independent changes to `tokens/colors.json` and `src/desktop/stylesheet.qss`, plus a build step to regenerate derived files.

**Tech Stack:** Python (build), QSS (Qt stylesheets), JSON (tokens/config)

## Global Constraints

- gray-400 changes from `#2e2e2e` to `#333333`
- gray-alpha scale uses rgba white values at 4%, 8%, 16% opacity
- Font stack: `"Geist Variable", Geist, -apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", Arial, sans-serif`
- Mono stack: `"Geist Mono", "SF Mono", Consolas, "Liberation Mono", monospace`
- Border-radius only on elements with visible `background-color` — transparent/sharp elements stay 0px
- Rebuild `.qbtheme` after all changes via `python tools/build.py --qbtheme-only`

---

### Task 1: Update tokens/colors.json (gray-400 + gray-alpha)

**Files:**
- Modify: `tokens/colors.json:9-21`

- [ ] **Step 1: Read current file to confirm state**

```
cat tokens/colors.json
```

- [ ] **Step 2: Change gray-400 from `#2e2e2e` to `#333333`**

In `tokens/colors.json`, change line that contains `"400": "#2e2e2e"` to `"400": "#333333"`.

- [ ] **Step 3: Add gray-alpha scale after the gray scale**

In `tokens/colors.json`, after the closing `}` of the `gray` object and before the `"accent"` key, add:

```json
    "gray-alpha": {
      "100": "rgba(255, 255, 255, 0.04)",
      "200": "rgba(255, 255, 255, 0.08)",
      "300": "rgba(255, 255, 255, 0.16)"
    },
```

- [ ] **Step 4: Verify file is valid JSON**

```
python -c "import json; json.load(open('tokens/colors.json')); print('valid')"
```

Expected output: `valid`

- [ ] **Step 5: Commit**

```
git add tokens/colors.json
git commit -m "feat: update gray-400 to #333333, add gray-alpha scale"
```

---

### Task 2: Regenerate config.json

**Files:**
- Regenerate: `dist/config.json`
- Modify: `src/desktop/config.json`

The build script reads `tokens/colors.json` and writes `dist/config.json`. We then copy it to `src/desktop/config.json`.

- [ ] **Step 1: Run build.py to regenerate**

```
python tools/build.py
```

Expected output includes `Generated: ...dist\config.json`

- [ ] **Step 2: Copy dist/config.json to src/desktop/config.json**

```
Copy-Item -Path dist/config.json -Destination src/desktop/config.json
```

- [ ] **Step 3: Verify gray-400 value is now `#333333` in config.json**

```
python -c "import json; c = json.load(open('src/desktop/config.json')); v = c['colors']['Palette.Mid']; print(f'Palette.Mid = {v}')"
```

Expected: `Palette.Mid = #333333`

- [ ] **Step 4: Commit**

```
git add src/desktop/config.json
git commit -m "chore: regenerate config.json with updated gray-400"
```

---

### Task 3: Update typography in stylesheet.qss

**Files:**
- Modify: `src/desktop/stylesheet.qss:1-497`

Changes: font-family on QWidget, font-size per widget type.

- [ ] **Step 1: Read current stylesheet**

```
cat src/desktop/stylesheet.qss | head -20
```

- [ ] **Step 2: Update global font-family and font-size**

Change the `QWidget` block (lines 5-10) from:

```qss
QWidget {
    background-color: #050505;
    color: #ededed;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", Arial, sans-serif;
    font-size: 13px;
}
```

to:

```qss
QWidget {
    background-color: #050505;
    color: #ededed;
    font-family: "Geist Variable", Geist, -apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", Arial, sans-serif;
    font-size: 13px;
}
```

- [ ] **Step 3: Update QHeaderView::section font-size**

Find `QHeaderView::section` block (around line 151) — currently `font-size: 12px` stays 12px, add `font-family` for mono if desired. **No change needed** (12px bold is correct for Geist label-12).

- [ ] **Step 4: Update QStatusBar font-size**

Find `QStatusBar` block (around line 105) — currently `font-size: 12px`. Stays 12px. **No change needed.**

- [ ] **Step 5: Update QTabBar::tab font-size**

Find `QTabBar::tab` block (around line 209) — currently `font-size: 13px`. Change to `font-size: 14px`.

```qss
QTabBar::tab {
    background: transparent;
    border: none;
    border-bottom: 2px solid transparent;
    padding: 8px 16px;
    color: #6e6e6e;
    font-size: 14px;
}
```

- [ ] **Step 6: Update QPushButton font-size**

Find `QPushButton` block (around line 228) — currently `font-size: 13px` (inherited). Change to `font-size: 14px`.

```qss
QPushButton {
    background: transparent;
    border: none;
    outline: none;
    padding: 4px 12px;
    color: #ededed;
    font-size: 14px;
    min-height: 22px;
}
```

- [ ] **Step 7: Update QLineEdit, QSpinBox, QDoubleSpinBox font-size**

Find the input fields block (around line 261) — add `font-size: 14px`.

```qss
QLineEdit, QSpinBox, QDoubleSpinBox {
    background-color: #121212;
    border: none;
    padding: 4px 8px;
    color: #ededed;
    font-size: 14px;
    min-height: 24px;
}
```

- [ ] **Step 8: Update QComboBox font-size**

Find `QComboBox` block (around line 284) — add `font-size: 14px`.

```qss
QComboBox {
    background-color: #111111;
    border: none;
    padding: 4px 8px;
    color: #ededed;
    font-size: 14px;
    min-height: 24px;
}
```

- [ ] **Step 9: Update QToolTip font-size**

Find `QToolTip` block (around line 485) — stays `font-size: 12px`. **No change needed.**

- [ ] **Step 10: Update QMenu::item font-size**

Find `QMenu::item` block (around line 41) — add `font-size: 14px`.

```qss
QMenu::item {
    padding: 6px 24px 6px 12px;
    font-size: 14px;
}
```

- [ ] **Step 11: Commit**

```
git add src/desktop/stylesheet.qss
git commit -m "feat: update typography with Geist font stack and sizes"
```

---

### Task 4: Add border-radius to backdrop elements

**Files:**
- Modify: `src/desktop/stylesheet.qss`

Add `border-radius` to elements with visible backgrounds.

- [ ] **Step 1: Add border-radius to QProgressBar**

Find `QProgressBar` block (around line 278). Change from:

```qss
QProgressBar {
    background-color: #121212;
    text-align: center;
}
```

to:

```qss
QProgressBar {
    background-color: #121212;
    text-align: center;
    border-radius: 6px;
}
```

- [ ] **Step 2: Add border-radius to QProgressBar::chunk**

After the QProgressBar block, add a chunk subcontrol:

```qss
QProgressBar::chunk {
    border-radius: 6px;
}
```

- [ ] **Step 3: Add border-radius to QPushButton**

Find `QPushButton:hover` block (around line 238) — add border-radius to the hover state:

```qss
QPushButton:hover {
    background-color: #111111;
    border-radius: 4px;
}
```

Also add to `QPushButton:default` (around line 251):

```qss
QPushButton:default {
    background-color: #2a2a2a;
    color: #ffffff;
    border-radius: 4px;
}
```

- [ ] **Step 4: Add border-radius to input fields**

Find `QLineEdit, QSpinBox, QDoubleSpinBox` block (around line 261). Add:

```qss
QLineEdit, QSpinBox, QDoubleSpinBox {
    background-color: #121212;
    border: none;
    border-radius: 4px;
    padding: 4px 8px;
    color: #ededed;
    font-size: 14px;
    min-height: 24px;
}
```

- [ ] **Step 5: Add border-radius to QComboBox**

Find `QComboBox` block (around line 284). Add:

```qss
QComboBox {
    background-color: #111111;
    border: none;
    border-radius: 4px;
    padding: 4px 8px;
    color: #ededed;
    font-size: 14px;
    min-height: 24px;
}
```

- [ ] **Step 6: Add border-radius to QComboBox dropdown**

Find `QComboBox QAbstractItemView` block (around line 301). Add:

```qss
QComboBox QAbstractItemView {
    background-color: #121212;
    border: none;
    border-radius: 6px;
    selection-background-color: #2a2a2a;
    selection-color: #ffffff;
}
```

- [ ] **Step 7: Add border-radius to QMenu**

Find `QMenu` block (around line 34). Add:

```qss
QMenu {
    background-color: #121212;
    border: none;
    border-radius: 8px;
    padding: 4px;
}
```

- [ ] **Step 8: Add border-radius to QTextEdit / QPlainTextEdit**

Find `QTextEdit, QPlainTextEdit` block (around line 405). Add:

```qss
QTextEdit, QPlainTextEdit {
    background-color: #121212;
    border: none;
    border-radius: 4px;
    color: #ededed;
}
```

- [ ] **Step 9: Add border-radius to QToolTip**

Find `QToolTip` block (around line 485). Add:

```qss
QToolTip {
    background-color: #111111;
    border: none;
    border-radius: 6px;
    color: #ededed;
    padding: 4px 8px;
    font-size: 12px;
}
```

- [ ] **Step 10: Add border-radius to QDialog**

Find `QDialog` block (around line 495). Add:

```qss
QDialog {
    background-color: #050505;
    border-radius: 12px;
}
```

- [ ] **Step 11: Add border-radius to QSlider grooves and sub-page**

Find `QSlider::groove:horizontal` block (around line 348). Change `border-radius: 2px` to `border-radius: 3px`:

```qss
QSlider::groove:horizontal {
    background: #1e1e1e;
    height: 4px;
    border-radius: 3px;
}
```

Find `QSlider::groove:vertical` block (around line 366). Change `border-radius: 2px` to `border-radius: 3px`:

```qss
QSlider::groove:vertical {
    background: #1e1e1e;
    width: 4px;
    border-radius: 3px;
}
```

Find `QSlider::sub-page:horizontal, QSlider::add-page:vertical` block (around line 384). Add:

```qss
QSlider::sub-page:horizontal, QSlider::add-page:vertical {
    background: #2a2a2a;
    border-radius: 3px;
}
```

- [ ] **Step 12: Commit**

```
git add src/desktop/stylesheet.qss
git commit -m "feat: add border-radius to backdrop elements"
```

---

### Task 5: Rebuild .qbtheme and verify

**Files:**
- Create: `dist/iriel.qbtheme`

- [ ] **Step 1: Run full build**

```
python tools/build.py --qbtheme-only
```

Expected output:
```
Building Iriel Dark v1.0.0
Generated: ...dist\config.json
Generated: ...dist\iriel-webui.css
Generated: ...dist\iriel.qbtheme
Build complete.
```

- [ ] **Step 2: Verify .qbtheme exists and is non-empty**

```
python -c "import os; sz = os.path.getsize('dist/iriel.qbtheme'); print(f'{sz} bytes')"
```

Expected: >80000 bytes

- [ ] **Step 3: Commit final build artifacts**

```
git add dist/
git commit -m "chore: rebuild .qbtheme with color, typography, and material updates"
```
