# 📁 Kego's File Sorter

> A simple Python tool that automatically sorts your messy folders into clean subfolders — PDFs, Images, Videos, and more.

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![GitHub release](https://img.shields.io/badge/Release-v1.0.0-success)](https://github.com/KegoCantAim/smart-file-organizer/releases)

---

## ✨ Features

- 🗂️ **Auto-sorts** files into folders based on type
- ⏰ **Runs on a schedule** (every 15 minutes to 24 hours)
- 🖱️ **Simple GUI** for configuration
- 🛡️ **Safe** — handles duplicate filenames without overwriting
- 🪶 **Lightweight** — just Python + a couple of small libraries
- 🪟 **Built as a `.exe`** — no Python install required for end users

---

## 📸 Preview

```
Downloads/
├── PDFs/
│   └── resume.pdf
├── Images/
│   ├── vacation.jpg
│   └── screenshot.png
├── Videos/
│   └── movie.mp4
└── archive.zip  ← untouched
```

---

## 🚀 Installation

### Option 1: Download the `.exe` (easiest)
1. Head to the [Releases](../../releases) page
2. Download `FileOrganizer.exe` and `OrganizerScheduler.exe`
3. Run `FileOrganizer.exe` to set your preferences
4. (Optional) Start `OrganizerScheduler.exe` to run in the background

### Option 2: Run from source (developers)
```bash
git clone https://github.com/KegoCantAim/smart-file-organizer.git
cd smart-file-organizer
pip install schedule
python gui.py          # opens the GUI
python scheduler.py    # background runner
```

---

## ⚙️ Configuration

Edit `settings.json` (auto-created on first run) or use the GUI:

| Setting             | What It Does                       | Default                |
|---------------------|------------------------------------|------------------------|
| `folder`            | Folder to organize                 | `~/Downloads`          |
| `interval_minutes`  | How often to organize              | `60` (1 hour)          |
| `enabled`           | Turn the scheduler on/off          | `true`                 |
| `run_on_startup`    | Auto-start with Windows            | `false`                |

---

## 🗂️ Project Structure

```
smart-file-organizer/
├── main.py              # Core organizing logic
├── gui.py               # GUI app (Tkinter)
├── scheduler.py         # Background scheduler
├── settings_manager.py  # Saves & loads settings
├── settings.json        # User settings (auto-generated)
├── build.py             # Helper script for building .exe
├── icon.ico             # App icon
└── README.md
```

---

## 🛠️ Building the `.exe` Yourself

```bash
pip install pyinstaller
python build.py
```

The compiled `.exe` files appear in the `dist/` folder.

---

## 🤝 Contributing

Pull requests welcome! For big changes, please open an issue first to discuss what you'd like to add.

---

## 📝 License

[MIT](LICENSE) — use this however you want.

---

## 🙏 Acknowledgments

- The Python community for making awesome libraries
- [PyInstaller](https://www.pyinstaller.org/) for easy `.exe` bundling
- Everyone who files bug reports and feature requests