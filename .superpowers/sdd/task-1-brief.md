### Task 1: Project Scaffolding

**Files:**
- Create: `tokens/colors.json`
- Create: `tokens/README.md`
- Create: `tools/build.py`
- Create: `tools/make-resource.py`
- Create: `tools/rcc/` (placeholder README — rcc binary downloaded separately)
- Create: `screenshots/.gitkeep`
- Create: `src/desktop/.gitkeep`
- Create: `src/webui/.gitkeep`
- Create: `.gitignore`
- Create: `.editorconfig`
- Create: `justfile`
- Create: `LICENSE`
- Create: `README.md`

**Interfaces:**
- Consumes: Nothing (first task)
- Produces: Complete directory skeleton, foundation configs

- [ ] **Step 1: Create directory structure**

```bash
mkdir -p tokens tools/rcc screenshots src/desktop src/webui .github/workflows docs/superpowers/specs docs/superpowers/plans
```

- [ ] **Step 2: Create .gitignore**

Write `.gitignore`:
```
# Build artifacts
*.qbtheme
resources.qrc

# Python
__pycache__/
*.pyc

# OS
.DS_Store
Thumbs.db

# IDE
.vscode/
.idea/
```

- [ ] **Step 3: Create .editorconfig**

Write `.editorconfig`:
```
root = true

[*]
indent_style = space
indent_size = 4
end_of_line = lf
charset = utf-8
trim_trailing_whitespace = true
insert_final_newline = true

[*.{json,css,qss,md,yml,yaml}]
indent_size = 2
```

- [ ] **Step 4: Create justfile**

Write `justfile`:
```makefile
# Build everything
build:
    python tools/build.py

# Build desktop theme only (qbtheme bundle)
build-desktop:
    python tools/build.py --desktop-only

# Build WebUI CSS only
build-webui:
    python tools/build.py --webui-only

# Clean build artifacts
clean:
    rm -f iriel.qbtheme src/desktop/config.json src/webui/iriel-webui.css resources.qrc
```

- [ ] **Step 5: Create LICENSE (MIT)**

Choose MIT license as it's standard for theme projects. Write to `LICENSE`.

- [ ] **Step 6: Create placeholder files**

Create `screenshots/.gitkeep`, `src/desktop/.gitkeep`, `src/webui/.gitkeep`.
Create `tools/rcc/README.md` with note about downloading Qt6 rcc.

- [ ] **Step 7: Commit scaffolding**

```bash
git init
git add .
git commit -m "chore: initial project scaffolding"
```
