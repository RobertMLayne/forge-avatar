# ForgeAvatar <img src="forgeavatar/assets/logo.png" width="42" />

Remaster tiny, blurry profile pictures into studio-quality avatars.

This repository preserves an incomplete packaging and documentation scaffold.
The original GitHub Actions files were empty. Automated wheel builds, Windows
executables, documentation deployment and the platform support listed below
remain unverified. See the [workflow status](docs/WORKFLOW-STATUS.md) for the
archived files and the scope of the scaffold test.

| Windows 11 | macOS | Linux |
| ---------- | ----- | ----- |
| ✅ first-class | ✅ | ✅ |

---

## Features 🚀

* **Super-resolution** (Real-ESRGAN ↔ OpenCV fallback)
* **GFPGAN** face clean-up (optional)
* **Auto colour revival** (white-balance + CLAHE)
* Gold-black-gold bezel, rounded-rectangle mask, drop shadow
* Drag-and-drop GUI with live preview
* Threaded batch mode
* Wheels, PyInstaller EXE, and docs deployment remain unresolved

---

## Installation

```bash
pip install forgeavatar          # core features
pip install realesrgan gfpgan    # (optional) extra quality
