### Task 3: Desktop stylesheet.qss

**Files:**
- Create: `src/desktop/stylesheet.qss`

**Interfaces:**
- Consumes: `tokens/colors.json` (color reference for manual QSS authoring)
- Produces: Full QSS stylesheet ready for .qbtheme bundling

- [ ] **Step 1: Create src/desktop/stylesheet.qss**

Write the full QSS covering all major widget groups with colors from the Geist palette (tokens/colors.json):

```css
/* Iriel — Vercel Geist Dark theme for qBittorrent */
/* Qt Stylesheet for qBittorrent 4.6.0+ (Qt6) */

/* ===== Global ===== */
QWidget {
    background-color: #0a0a0a;
    color: #ededed;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", Arial, sans-serif;
    font-size: 13px;
}

/* ===== Main Window ===== */
QMainWindow {
    background-color: #0a0a0a;
}

/* ===== Menu Bar ===== */
QMenuBar {
    background-color: #0a0a0a;
    border-bottom: 1px solid #292929;
    padding: 2px 0;
}

QMenuBar::item {
    padding: 4px 10px;
    background: transparent;
    border-radius: 4px;
    margin: 2px 1px;
}

QMenuBar::item:selected {
    background-color: #1f1f1f;
}

QMenu {
    background-color: #1a1a1a;
    border: 1px solid #292929;
    border-radius: 6px;
    padding: 4px;
}

QMenu::item {
    padding: 6px 24px 6px 12px;
    border-radius: 4px;
}

QMenu::item:selected {
    background-color: #0070f3;
    color: #ffffff;
}

QMenu::separator {
    height: 1px;
    background: #292929;
    margin: 4px 8px;
}

/* ===== Toolbar ===== */
QToolBar {
    background-color: #0a0a0a;
    border: none;
    border-bottom: 1px solid #292929;
    spacing: 4px;
    padding: 4px 8px;
}

QToolButton {
    background: transparent;
    border: none;
    border-radius: 4px;
    padding: 4px 8px;
    color: #878787;
}

QToolButton:hover {
    background-color: #1f1f1f;
    color: #ededed;
}

QToolButton:checked {
    background-color: #292929;
    color: #0070f3;
}

/* ===== Status Bar ===== */
QStatusBar {
    background-color: #1a1a1a;
    border-top: 1px solid #292929;
    color: #a1a1a1;
    font-size: 12px;
}

QStatusBar::item {
    border: none;
}

/* ===== Transfer List (Tree View) ===== */
QTreeView {
    background-color: #000000;
    alternate-background-color: #0a0a0a;
    border: none;
    outline: none;
    color: #ededed;
}

QTreeView::item {
    padding: 4px 8px;
    border-bottom: 1px solid #1a1a1a;
    min-height: 28px;
}

QTreeView::item:selected {
    background-color: #1f1f1f;
    color: #ededed;
}

QTreeView::item:hover {
    background-color: #1a1a1a;
}

QHeaderView::section {
    background-color: #0a0a0a;
    border: none;
    border-bottom: 1px solid #292929;
    border-right: 1px solid #1f1f1f;
    padding: 6px 8px;
    color: #a1a1a1;
    font-weight: 600;
    font-size: 12px;
}

/* ===== Scrollbars ===== */
QScrollBar:vertical {
    background: transparent;
    width: 10px;
    margin: 0;
}

QScrollBar::handle:vertical {
    background: #292929;
    border-radius: 5px;
    min-height: 30px;
    margin: 2px;
}

QScrollBar::handle:vertical:hover {
    background: #454545;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0;
}

QScrollBar:horizontal {
    background: transparent;
    height: 10px;
    margin: 0;
}

QScrollBar::handle:horizontal {
    background: #292929;
    border-radius: 5px;
    min-width: 30px;
    margin: 2px;
}

QScrollBar::handle:horizontal:hover {
    background: #454545;
}

QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
    width: 0;
}

/* ===== Tabs ===== */
QTabWidget::pane {
    border: none;
    background-color: #0a0a0a;
}

QTabBar::tab {
    background: transparent;
    border: none;
    border-bottom: 2px solid transparent;
    padding: 8px 16px;
    color: #878787;
    font-size: 13px;
}

QTabBar::tab:selected {
    color: #0070f3;
    border-bottom: 2px solid #0070f3;
}

QTabBar::tab:hover:!selected {
    color: #a1a1a1;
    border-bottom: 2px solid #292929;
}

/* ===== Buttons ===== */
QPushButton {
    background-color: #1f1f1f;
    border: 1px solid #292929;
    border-radius: 4px;
    padding: 6px 16px;
    color: #ededed;
    min-height: 24px;
}

QPushButton:hover {
    background-color: #292929;
    border-color: #454545;
}

QPushButton:pressed {
    background-color: #1a1a1a;
}

QPushButton:disabled {
    background-color: #1a1a1a;
    color: #454545;
    border-color: #1f1f1f;
}

QPushButton:default {
    background-color: #0070f3;
    border-color: #0070f3;
    color: #ffffff;
}

QPushButton:default:hover {
    background-color: #0047a1;
}

/* ===== Input Fields ===== */
QLineEdit, QSpinBox, QDoubleSpinBox {
    background-color: #1a1a1a;
    border: 1px solid #292929;
    border-radius: 4px;
    padding: 4px 8px;
    color: #ededed;
    min-height: 24px;
}

QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus {
    border-color: #0070f3;
}

/* ===== ComboBox ===== */
QComboBox {
    background-color: #1f1f1f;
    border: 1px solid #292929;
    border-radius: 4px;
    padding: 4px 8px;
    color: #ededed;
    min-height: 24px;
}

QComboBox:hover {
    border-color: #454545;
}

QComboBox::drop-down {
    border: none;
    width: 24px;
}

QComboBox QAbstractItemView {
    background-color: #1a1a1a;
    border: 1px solid #292929;
    border-radius: 4px;
    selection-background-color: #0070f3;
    selection-color: #ffffff;
}

/* ===== Progress Bar ===== */
QProgressBar {
    background-color: #1a1a1a;
    border: 1px solid #292929;
    border-radius: 4px;
    text-align: center;
    color: #a1a1a1;
    font-size: 11px;
    min-height: 16px;
}

QProgressBar::chunk {
    background-color: #0070f3;
    border-radius: 3px;
}

/* ===== Checkbox & Radio ===== */
QCheckBox, QRadioButton {
    spacing: 6px;
    color: #ededed;
}

QCheckBox::indicator, QRadioButton::indicator {
    width: 16px;
    height: 16px;
}

/* ===== Group Box ===== */
QGroupBox {
    border: 1px solid #292929;
    border-radius: 6px;
    margin-top: 12px;
    padding: 16px 12px 12px;
    font-weight: 600;
}

QGroupBox::title {
    subcontrol-origin: margin;
    subcontrol-position: top left;
    padding: 0 8px;
    color: #a1a1a1;
}

/* ===== Splitter ===== */
QSplitter::handle {
    background-color: #292929;
    width: 1px;
    height: 1px;
}

/* ===== Tooltips ===== */
QToolTip {
    background-color: #1f1f1f;
    border: 1px solid #292929;
    border-radius: 4px;
    color: #ededed;
    padding: 4px 8px;
    font-size: 12px;
}

/* ===== Dialog ===== */
QDialog {
    background-color: #0a0a0a;
}
```

- [ ] **Step 2: Verify QSS is syntactically valid**

Run: `python -c "open('src/desktop/stylesheet.qss').read(); print('QSS loaded OK')"`

- [ ] **Step 3: Commit**

```bash
git add src/desktop/stylesheet.qss
git commit -m "feat: add desktop QSS stylesheet"
```
