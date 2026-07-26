### Task 4: Full WebUI CSS

**Files:**
- Modify: `src/webui/iriel-webui.css`

**Interfaces:**
- Consumes: `tokens/colors.json` for color values
- Produces: Complete WebUI CSS theme

- [ ] **Step 1: Write full WebUI CSS**

Replace the placeholder in `src/webui/iriel-webui.css` with comprehensive CSS:

```css
/* Iriel — Vercel Geist Dark theme for qBittorrent WebUI */

:root {
  --bg-100: #0a0a0a;
  --bg-200: #000000;
  --gray-100: #1a1a1a;
  --gray-200: #1f1f1f;
  --gray-300: #292929;
  --gray-400: #2e2e2e;
  --gray-500: #454545;
  --gray-600: #878787;
  --gray-700: #8f8f8f;
  --gray-800: #7d7d7d;
  --gray-900: #a1a1a1;
  --gray-1000: #ededed;
  --accent-blue: #0070f3;
  --accent-blue-soft: #0047a1;
  --green: #3fb950;
  --orange: #d29922;
  --red: #f85149;
  --purple: #bc8cff;
  --radius: 6px;
  --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", "Helvetica Neue", Arial, sans-serif;
  --font-mono: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
}

/* ===== Base ===== */
* {
  scrollbar-width: thin;
  scrollbar-color: var(--gray-300) transparent;
}

body {
  background-color: var(--bg-100);
  color: var(--gray-1000);
  font-family: var(--font-sans);
  font-size: 13px;
  line-height: 1.5;
}

a {
  color: var(--accent-blue);
  text-decoration: none;
}

a:hover {
  text-decoration: underline;
}

/* ===== Navigation / Sidebar ===== */
.nav, .sidebar, [class*="Menu"], [class*="Navigation"] {
  background-color: var(--bg-100);
  border-right: 1px solid var(--gray-300);
}

.nav a, .sidebar a {
  color: var(--gray-900);
}

.nav a:hover, .sidebar a:hover {
  color: var(--gray-1000);
  background-color: var(--gray-100);
}

.nav a.active, .sidebar a.active {
  color: var(--accent-blue);
  background-color: var(--gray-100);
}

/* ===== Torrent Table ===== */
table, .dynamicTable, [class*="Table"] {
  background-color: var(--bg-200);
  border-collapse: collapse;
}

th, [class*="Table"] th {
  background-color: var(--bg-100);
  border-bottom: 1px solid var(--gray-300);
  color: var(--gray-900);
  font-weight: 600;
  font-size: 12px;
  padding: 8px 12px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

td, [class*="Table"] td {
  border-bottom: 1px solid var(--gray-100);
  padding: 6px 12px;
  color: var(--gray-1000);
}

tr:hover td {
  background-color: var(--gray-100);
}

tr.selected td {
  background-color: var(--gray-200);
}

/* ===== Buttons ===== */
button, .btn, [class*="Button"] {
  background-color: var(--gray-200);
  border: 1px solid var(--gray-300);
  border-radius: var(--radius);
  color: var(--gray-1000);
  padding: 6px 16px;
  font-family: var(--font-sans);
  font-size: 13px;
  cursor: pointer;
  min-height: 32px;
}

button:hover, .btn:hover {
  background-color: var(--gray-300);
  border-color: var(--gray-500);
}

button:active, .btn:active {
  background-color: var(--gray-100);
}

button.primary, .btn-primary {
  background-color: var(--accent-blue);
  border-color: var(--accent-blue);
  color: #ffffff;
}

button.primary:hover, .btn-primary:hover {
  background-color: var(--accent-blue-soft);
}

/* ===== Forms ===== */
input, select, textarea {
  background-color: var(--gray-100);
  border: 1px solid var(--gray-300);
  border-radius: var(--radius);
  color: var(--gray-1000);
  padding: 6px 10px;
  font-family: var(--font-sans);
  font-size: 13px;
  min-height: 32px;
}

input:focus, select:focus, textarea:focus {
  border-color: var(--accent-blue);
  outline: none;
  box-shadow: 0 0 0 1px var(--accent-blue);
}

input::placeholder {
  color: var(--gray-600);
}

/* ===== Status Indicators ===== */
.status-downloading, [class*="downloading"] {
  color: var(--green);
}

.status-uploading, [class*="uploading"] {
  color: var(--accent-blue);
}

.status-error, [class*="error"] {
  color: var(--red);
}

.status-stalled, [class*="stalled"] {
  color: var(--orange);
}

.status-checking, [class*="checking"], [class*="queued"] {
  color: var(--purple);
}

/* ===== Progress Bar ===== */
progress, [class*="Progress"] {
  background-color: var(--gray-100);
  border-radius: 2px;
  height: 4px;
}

progress::-webkit-progress-bar {
  background-color: var(--gray-100);
  border-radius: 2px;
}

progress::-webkit-progress-value {
  background-color: var(--accent-blue);
  border-radius: 2px;
}

/* ===== Modal / Dialog ===== */
.modal, [class*="Modal"], [class*="Dialog"] {
  background-color: var(--bg-100);
  border: 1px solid var(--gray-300);
  border-radius: 8px;
  box-shadow: 0 4px 24px rgba(0, 0, 0, 0.4);
}

.modal-header, [class*="ModalHeader"] {
  border-bottom: 1px solid var(--gray-300);
  padding: 16px;
}

.modal-body {
  padding: 16px;
}

.modal-footer {
  border-top: 1px solid var(--gray-300);
  padding: 12px 16px;
}

/* ===== Dropdown / Context Menu ===== */
.dropdown, [class*="Dropdown"], [class*="ContextMenu"] {
  background-color: var(--gray-100);
  border: 1px solid var(--gray-300);
  border-radius: var(--radius);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
}

/* ===== Filter/Search bar ===== */
[class*="filter"], [class*="search"], [class*="Filter"], [class*="Search"] {
  background-color: var(--gray-100);
  border: 1px solid var(--gray-300);
  border-radius: var(--radius);
}
```

- [ ] **Step 2: Verify CSS is well-formed**

Run: `python -c "css=open('src/webui/iriel-webui.css').read(); print(f'WebUI CSS loaded: {len(css)} bytes')"`

- [ ] **Step 3: Commit**

```bash
git add src/webui/iriel-webui.css
git commit -m "feat: add WebUI CSS theme"
```
