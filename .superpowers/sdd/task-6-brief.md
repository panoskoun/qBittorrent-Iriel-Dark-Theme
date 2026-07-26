### Task 6: GitHub Actions CI

**Files:**
- Create: `.github/workflows/build.yml`
- Create: `.github/workflows/release.yml`

**Interfaces:**
- Consumes: All source files
- Produces: Built artifacts on push and release

- [ ] **Step 1: Create `.github/workflows/build.yml`**

```yaml
name: Build

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - name: Install Qt6 rcc
        uses: jurplel/install-qt-action@v4
        with:
          version: "6.6"
          modules: "qtbase"
      - name: Generate theme files
        run: python tools/build.py
      - name: Bundle .qbtheme
        run: |
          rcc -binary -o iriel.qbtheme resources.qrc 2>/dev/null || \
          python -c "
          import subprocess, os
          with open('resources.qrc', 'w') as f:
              f.write('''<!DOCTYPE RCC><RCC version=\"1.0\">
          <qresource>
              <file alias=\"stylesheet.qss\">src/desktop/stylesheet.qss</file>
              <file alias=\"config.json\">src/desktop/config.json</file>
          </qresource>
      </RCC>''')
          " && python tools/build.py
      - name: Upload artifacts
        uses: actions/upload-artifact@v4
        with:
          name: iriel-theme
          path: |
            iriel.qbtheme
            src/webui/iriel-webui.css
```

- [ ] **Step 2: Create `.github/workflows/release.yml`**

```yaml
name: Release

on:
  push:
    tags:
      - "v*"

jobs:
  release:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"
      - name: Install Qt6 rcc
        uses: jurplel/install-qt-action@v4
        with:
          version: "6.6"
          modules: "qtbase"
      - name: Build theme
        run: |
          python tools/build.py
          rcc -binary -o iriel.qbtheme resources.qrc
          rm resources.qrc
      - name: Create release
        uses: softprops/action-gh-release@v2
        with:
          files: |
            iriel.qbtheme
            src/webui/iriel-webui.css
          generate_release_notes: true
```

- [ ] **Step 3: Commit**

```bash
git add .github/
git commit -m "ci: add build and release workflows"
```
