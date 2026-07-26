# Build everything
build:
    python tools/build.py

# Build with accent variant (blue, green, purple, orange, red)
build-variant variant:
    python tools/build.py --variant {{variant}}

# Build desktop theme only (qbtheme bundle)
build-desktop:
    python tools/build.py --desktop-only

# Build WebUI CSS only
build-webui:
    python tools/build.py --webui-only

# Build .qbtheme bundle (requires rcc)
qbtheme:
    python tools/build.py --qbtheme-only

# Build everything including qbtheme
all: build qbtheme

# Clean build artifacts
clean:
    rm -f iriel.qbtheme src/desktop/config.json src/webui/iriel-webui.css resources.qrc
