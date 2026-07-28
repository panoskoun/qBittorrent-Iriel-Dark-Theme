# Iriel Geist Refresh — Colors, Typography, Materials

Date: 2026-07-27
Status: Design — awaiting implementation

## Overview

Update the Iriel qBittorrent theme to better align with the Vercel Geist design system across three areas: colors (semantic gray scale steps), typography (Geist label/copy/mono hierarchy), and materials (border-radius on backdrop elements).

---

## 1. Colors

### Gray Scale Revision

Only one value changes: gray-400 from `#2e2e2e` → `#333333`. All other steps remain as-is.

| Step | Current | Proposed | Geist Role |
|------|---------|----------|------------|
| 100 | `#1a1a1a` | `#1a1a1a` | Component bg default |
| 200 | `#1f1f1f` | `#1f1f1f` | Component bg hover |
| 300 | `#292929` | `#292929` | Component bg active |
| 400 | `#2e2e2e` | `#333333` | **Default border** |
| 500 | `#454545` | `#454545` | Hover border |
| 600 | `#878787` | `#878787` | Active border |
| 700 | `#8f8f8f` | `#8f8f8f` | High contrast bg |
| 800 | `#7d7d7d` | `#7d7d7d` | Hover high contrast bg |
| 900 | `#a1a1a1` | `#a1a1a1` | Secondary text/icons |
| 1000| `#ededed` | `#ededed` | Primary text/icons |

### New: Gray-Alpha Scale (transparent overlays)

Add to `tokens/colors.json`:

| Step | Value | Use |
|------|-------|-----|
| 100 | `rgba(255,255,255,0.04)` | Subtle hover/active tint |
| 200 | `rgba(255,255,255,0.08)` | Deeper overlay |
| 300 | `rgba(255,255,255,0.16)` | Strong overlay |

### Files to update

- `tokens/colors.json` — gray-400 value, add gray-alpha section
- `src/desktop/config.json` — regenerate via `build.py`

---

## 2. Typography

### Font Family

Primary: `"Geist Variable", Geist, -apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", Arial, sans-serif`

Mono: `"Geist Mono", "SF Mono", Consolas, "Liberation Mono", monospace`

The Geist font files are not bundled — the stack falls back gracefully to system fonts.

### Size Mapping

| Widget | Current | Proposed | Geist Token |
|--------|---------|----------|-------------|
| Global default | 13px | 13px | label-13 |
| Column headers | 12px bold | 12px bold | label-12 |
| Buttons | 13px | 14px | button-14 |
| ComboBox / Input | 13px | 14px | label-14 |
| Tab labels | 13px | 14px | label-14 |
| Status bar | 12px | 12px | label-12 |
| Tooltip | 12px | 12px | label-12 |
| Transfer list | 13px | 13px | label-13 |
| Log/technical text | 13px | 13px mono | label-13-mono |
| Menu items | 13px | 14px | label-14 |

### Files to update

- `src/desktop/stylesheet.qss` — font-family on QWidget, per-widget font-size

---

## 3. Materials — Curvature

### Principles

- **Only elements with a visible backdrop** get border-radius. Transparent/inline elements stay sharp.
- Follows Geist material tiers: Surface (6px) → Floating (12px) → Fullscreen (16px).
- Existing 5px scrollbar handles are kept (already correct).

### Surface Tier (4-6px radius)

| Element | Background | Radius |
|---------|-----------|--------|
| QProgressBar (groove) | `#121212` | 6px |
| QProgressBar::chunk (bar) | varies | 6px |
| QPushButton (hover bg) | `#111111` | 4px |
| QLineEdit / QSpinBox | `#121212` | 4px |
| QComboBox | `#111111` | 4px |
| QTextEdit / QPlainTextEdit | `#121212` | 4px |
| QSlider::groove | `#1e1e1e` | 3px |
| QSlider::handle (circular) | `#ededed` | 50% (implicit circle) |
| Scrollbar handles | `#1e1e1e` | 5px (unchanged) |

### Floating Tier (8-12px radius)

| Element | Background | Radius |
|---------|-----------|--------|
| QMenu | `#121212` | 8px |
| QDialog | `#050505` | 12px |
| QToolTip | `#111111` | 6px |
| ComboBox dropdown | `#121212` | 6px |

### Sharp (0px, no visible backdrop)

- QMainWindow, QToolBar, QMenuBar
- QTreeView::item, QTableView::item, QListView::item
- QTabBar::tab, QTabWidget::pane
- QStatusBar, QHeaderView::section
- QCheckBox::indicator (too small)
- QFrame separators
- QSplitter::handle
- QDockWidget
- QSizeGrip

### Files to update

- `src/desktop/stylesheet.qss` — add `border-radius` to the elements listed above

---

---

## 4. Borders

Add `1px solid` borders to interactive input/button widgets using Geist border colors. Interactive widgets get a visible boundary; container/structural elements stay borderless.

### Rules

- **Default border:** `1px solid #333333` (gray-400)
- **Hover border:** `1px solid #454545` (gray-500)
- Only on widgets with a visible `background-color` backdrop
- Pushes content inward by 1px — existing padding accounts for this

### Elements to receive border

| Selector | Default | Hover | Focus |
|----------|---------|-------|-------|
| QLineEdit, QSpinBox, QDoubleSpinBox | `#333333` | `#454545` | — |
| QComboBox | `#333333` | `#454545` | — |
| QTextEdit, QPlainTextEdit | `#333333` | — | — |
| QPushButton:default (pressed/active state) | `#333333` | — | — |
| QPushButton:hover (non-default) | — | `#454545` | — |

### Stay borderless

QToolBar, QMenuBar, QMenu, QTabBar, QStatusBar, QTreeView, QTableView, QListView, QHeaderView, QDialog, QToolTip, QDockWidget, QSplitter, QSizeGrip, QProgressBar, QSlider, QCheckBox::indicator (has own border).

---

## Implementation Order

1. ~~Update tokens/colors.json (gray-400 + gray-alpha)~~ ✓
2. ~~Regenerate src/desktop/config.json~~ ✓
3. ~~Update stylesheet.qss typography + border-radius~~ ✓
4. Add border to interactive widgets in stylesheet.qss
5. Rebuild `.qbtheme` via `build.py --qbtheme-only`

---

## Open Questions (Resolved)

- **Font bundling:** Not bundling Geist fonts. System-fallback only.
- **Border-radius on small elements:** Checkbox indicators stay 0px (too small to show radius meaningfully).
- **Slider handle:** Already circular via `width/height` + implicit radius; no change needed.
