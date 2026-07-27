# Build everything
build:
    python tools/build.py

# Build desktop config.json only
build-desktop:
    python tools/build.py --desktop-only

# Build WebUI CSS only
build-webui:
    python tools/build.py --webui-only

# Build .qbtheme bundle (requires rcc)
qbtheme: build
    python tools/build.py --qbtheme-only

# Build everything including .qbtheme
all: qbtheme

# Clean build artifacts
clean:
    rm -f dist/iriel.qbtheme dist/config.json dist/iriel-webui.css src/desktop/resources.qrc
