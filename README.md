# HoloClick 🌌 
*(Open-Source AI Virtual Mouse)*

**Developed by:** Shiva | [geniusdevelopers.space](https://geniusdevelopers.space)

![Platform: Windows & macOS](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS-blue)
![Python Version](https://img.shields.io/badge/Python-3.9%2B-blue)
![License: MIT](https://img.shields.io/badge/License-MIT-green)

**HoloClick** is an innovative, touchless AI virtual mouse. Built with **MediaPipe** and **OpenCV**, it utilizes advanced real-time hand-tracking and Exponential Moving Average algorithms to give you a perfectly smooth, hardware-like cursor. No physical mouse required—just point to move, and pinch to click. Welcome to the future of touchless computing!

---

## ✨ Features

- **Cross-Platform Compatibility:** Fully tested and working on both **Windows** and **macOS**.
- **Jitter-Free Click Lock:** Just before the click registers, the cursor's coordinates are temporarily "locked." This completely eliminates the annoying slip/jitter that plagues most virtual mice.
- **Silky Smooth Movement:** Uses Exponential Moving Average (EMA) smoothing to ensure the cursor glides across your screen without shaking.
- **Fast Pointer Speed:** Mapped intelligently so you only need to move your hand in a small physical box to reach the edges of your entire monitor.

---

## 🚀 How to Use (Controls)

1. **Move the Pointer:** Point your **Index Finger** at the camera. Keep your thumb relaxed and away from the index finger.
2. **Left Click:** Pinch your **Index Finger Tip** and **Thumb Tip** together. 

---

## 💻 Installation for Developers

If you want to run the python code directly on your machine (Mac or Windows):

### 1. Clone & Setup
```bash
git clone https://github.com/yourusername/HoloClick.git
cd HoloClick
```

### 2. Create Virtual Environment & Install Dependencies
**On Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

**On macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```
*(Note for Mac: If you face issues with `mediapipe` dropping the `solutions` API, install version `0.10.14` specifically via `pip install mediapipe==0.10.14 --no-compile`)*

### 3. Run the App
```bash
python main.py
```

---

## 📦 Exporting to `.exe` (Windows) or `.app` (Mac)

You can package HoloClick into a standalone executable so that anyone can use it without installing Python!

**First, install PyInstaller:**
```bash
pip install pyinstaller
```

**Build Command (Run this on the OS you want to build for):**
```bash
pyinstaller --noconfirm --windowed --collect-data mediapipe --name "HoloClick" main.py
```

- **If you run this on Windows**, it will generate `HoloClick.exe` in the `dist/` folder.
- **If you run this on macOS**, it will generate `HoloClick.app` in the `dist/` folder.

---

## 🔒 Important System Permissions

Because this software takes control of your actual mouse cursor, your Operating System must explicitly grant it permission.

- **macOS Users:** You must go to **System Settings > Privacy & Security > Accessibility** and allow your Terminal/App. You must also grant **Camera** access.
- **Windows Users:** Windows usually allows mouse control by default, but you may need to click "Yes / Allow" when prompted by your Antivirus or Camera Privacy settings.

---
### Let's build the future, hands-free! 
*If you like this project, please give it a ⭐ on GitHub!*
