# Qt6 Resource Compiler (rcc)

To build .qbtheme files, you need the Qt6 `rcc` binary.

## Option 1: Download from Qt

Download Qt6 from https://doc.qt.io/qt-6/ and use the bundled rcc.

## Option 2: Use from package manager

- macOS: `brew install qt`
- Linux: `apt install qt6-base-dev` or equivalent
- Windows: Install Qt via online installer or vcpkg: `vcpkg install qt6`

## Option 3: Pre-built binary

Place the `rcc` binary in this directory. The build script will find it here.

For CI, use the `jurplel/install-qt-action` GitHub Action which provides rcc.
