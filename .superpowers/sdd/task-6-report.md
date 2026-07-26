# Task 6: GitHub Actions CI — Report

**Status:** Complete

## Created Files
- `.github/workflows/build.yml` — Builds theme on push/PR to `main`, bundles `.qbtheme`, uploads artifacts
- `.github/workflows/release.yml` — Builds and publishes release assets when a `v*` tag is pushed

## Commit
`303a15f` — `ci: add build and release workflows`

## Notes
- Build workflow uses `jurplel/install-qt-action@v4` for Qt6 rcc and falls back to a Python-based approach if rcc is unavailable
- Release workflow uses `softprops/action-gh-release@v2` with auto-generated release notes
- Both workflows upload `iriel.qbtheme` and `src/webui/iriel-webui.css` as assets
