# Task 1 Fixes

Fix these issues found by the task reviewer on commit `f6f5c8c`:

**Fix 1: tokens/colors.json** — Replace the current content with the correct Geist palette structure matching the design spec:

```json
{
  "name": "Iriel Dark",
  "version": "1.0.0",
  "description": "Vercel Geist-inspired dark theme for qBittorrent",
  "palette": {
    "background": {
      "100": "#0a0a0a",
      "200": "#000000"
    },
    "gray": {
      "100": "#1a1a1a",
      "200": "#1f1f1f",
      "300": "#292929",
      "400": "#2e2e2e",
      "500": "#454545",
      "600": "#878787",
      "700": "#8f8f8f",
      "800": "#7d7d7d",
      "900": "#a1a1a1",
      "1000": "#ededed"
    },
    "accent": {
      "blue": "#0070f3",
      "blueSoft": "#0047a1"
    },
    "semantic": {
      "green": "#3fb950",
      "orange": "#d29922",
      "red": "#f85149",
      "purple": "#bc8cff"
    }
  }
}
```

**Fix 2: .gitattributes** — Create `.gitattributes` with:
```
* text=auto eol=lf
```

**Fix 3: LICENSE** — Change copyright holder from "Iriel" to "The Iriel Authors" in the MIT license.

After making all fixes, run:
```bash
git add -A && git commit -m "fix: correct tokens/colors.json and add .gitattributes"
```

Verify: `Get-ChildItem` shows `.gitattributes` exists. Read `tokens/colors.json` confirms correct structure.
