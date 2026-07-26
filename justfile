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
