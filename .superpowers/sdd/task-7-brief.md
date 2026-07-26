### Task 7: Maintenance Skills

**Files:**
- Create: `.opencode/skills/iriel-color-management/SKILL.md`
- Create: `.opencode/skills/iriel-qbtheme-build/SKILL.md`

- [ ] **Step 1: Create `.opencode/skills/iriel-color-management/SKILL.md`**

```markdown
# Iriel Color Management

When updating theme colors:

1. Edit `tokens/colors.json` — this is the single source of truth
2. Run `just build` to regenerate `config.json` and `iriel-webui.css`
3. Update `src/desktop/stylesheet.qss` manually (QSS doesn't support CSS variables)
4. Run `just qbtheme` to rebuild the .qbtheme bundle
5. Test in qBittorrent by loading the .qbtheme or WebUI CSS
```

- [ ] **Step 2: Create `.opencode/skills/iriel-qbtheme-build/SKILL.md`**

```markdown
# Iriel qBittorrent Theme Build

## Building

- `just build` — generate config.json and WebUI CSS from tokens
- `just build-desktop` — desktop files only
- `just build-webui` — WebUI CSS only
- `just qbtheme` — build .qbtheme bundle (requires rcc)
- `just all` — full build including .qbtheme

## Testing Desktop Theme

1. Run `just all`
2. Open qBittorrent → Tools → Preferences → Behaviour
3. Check "Use custom UI Theme" and select `iriel.qbtheme`
4. Restart qBittorrent

## Testing WebUI Theme

1. Run `just build-webui`
2. Use Stylus browser extension with the generated `src/webui/iriel-webui.css`
3. Or configure reverse proxy to inject the CSS

## Release Process

1. Update version in `tokens/colors.json`
2. Commit changes
3. Tag: `git tag v1.0.0 && git push origin v1.0.0`
4. GitHub Actions builds and publishes release automatically
```

- [ ] **Step 3: Commit**

```bash
git add .opencode/
git commit -m "docs: add maintenance skills"
```
