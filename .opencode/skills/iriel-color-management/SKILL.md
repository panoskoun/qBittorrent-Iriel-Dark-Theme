# Iriel Color Management

When updating theme colors:

1. Edit `tokens/colors.json` — this is the single source of truth
2. Run `just build` to regenerate `config.json` and `iriel-webui.css`
3. Update `src/desktop/stylesheet.qss` manually (QSS doesn't support CSS variables)
4. Run `just qbtheme` to rebuild the .qbtheme bundle
5. Test in qBittorrent by loading the .qbtheme or WebUI CSS
