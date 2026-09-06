<div align="center">

# 🖼️ File Automation Kit — Easy Image Resizer
### **Instant • 100% Private • In-Browser & Completely Offline**

A beautiful, responsive, blazing-fast image resizer with delightful **anime mascot animations** — **your files never leave your device**.

[![Live Demo](https://img.shields.io/badge/🚀_Live_Demo-GitHub_Pages-2563eb?style=for-the-badge&logo=github)](https://sameer-ansari-dev.github.io/file-automation-kit/)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)
[![PRs Welcome](https://img.shields.io/badge/PRs-Welcome-brightgreen.svg?style=for-the-badge)](https://github.com/sameer-ansari-dev/file-automation-kit/pulls)

<br/>

### 👉 **[Click Here to Launch Live in Your Browser (No Install Needed)](https://sameer-ansari-dev.github.io/file-automation-kit/)** 👈

<br/>

<img src="https://github.com/sameer-ansari-dev/file-automation-kit/blob/main/static/images/Resized_1.jpg" alt="Drag & drop interface" width="680"/>
<img src="https://github.com/sameer-ansari-dev/file-automation-kit/blob/main/static/images/Resized_2.jpg" alt="Success screen with preview" width="680"/>

</div>

---

## 🌟 Why People Love It

- 🚀 **Zero Server Overhead**: Runs 100% client-side via HTML5 Canvas on GitHub Pages (`github.io`).
- 🪄 **Cute Animated Anime Mascot**: Enjoy an adorable chibi wizard mascot casting resizing magic with a glowing star wand, twitching cat ears, blinking anime eyes, and victory celebration screens!
- 📱 **100% Responsive Design**: Fluid mobile-first UI (`clamp()` typography, CSS grid) that looks flawless on iPhone, Android, iPad, Mac, and PC.
- ⚡ **One-Click Quick Presets**:
  - 📸 **Instagram**: `1080 px`
  - 💬 **WhatsApp**: `800 px`
  - 🌐 **Website**: `1200 px`
  - 🏷️ **Small**: `500 px`
- 📐 **Smart Aspect Ratio Calculation**: Custom width with auto proportional height (simply leave Height blank).
- 🔒 **100% Private & Offline**: Zero uploads, zero telemetry, zero cookies. Everything executes directly inside your machine or browser.
- 🐍 **Dual-Engine Flexibility**: Use the static in-browser app OR the Python Flask backend with Pillow's high-grade Lanczos resampling.

---

## 🏗️ Architecture & Dual-Mode Options

This repository offers two seamless ways to resize images:

| Feature | 🌐 In-Browser Client-Side (`index.html`) | 🐍 Python Flask Backend (`app.py`) |
| :--- | :--- | :--- |
| **Hosting** | **GitHub Pages (`github.io`)** | Localhost / Render / Railway / Cloud |
| **Server Needed?** | ❌ None (Static HTML/CSS/JS) | ✅ Python 3.8+ & Flask |
| **Engine** | HTML5 Canvas Multi-Step Step-Down Filter | Python Pillow (`PIL`) Lanczos Resampling |
| **Upload Latency** | ⚡ 0 ms (Processed in RAM) | Depends on network/local disk |
| **Animations** | Chibi Anime Mascot + 60fps Micro-interactions | Chibi Anime Mascot + 60fps Micro-interactions |
| **Privacy** | 100% In-Browser (Files never leave RAM) | 100% Local (Saved in `samples/outputs`) |

---

## 🚀 Quick Start Guide

### Option 1: Use Live on GitHub Pages (Instant)

Visit **[https://sameer-ansari-dev.github.io/file-automation-kit/](https://sameer-ansari-dev.github.io/file-automation-kit/)** in any browser. No installation or setup required!

---

### Option 2: Run Python Flask App Locally

```bash
# 1. Clone the repository
git clone https://github.com/sameer-ansari-dev/file-automation-kit.git
cd file-automation-kit

# 2. Create and activate a virtual environment
# On Windows:
python -m venv venv
venv\Scripts\activate

# On macOS / Linux:
python3 -m venv venv
source venv/bin/activate

# 3. Install required dependencies
pip install -r requirements.txt

# 4. Run the application
python app.py
```

Open your browser and navigate to **`http://127.0.0.1:5000`**.

---

### Option 3: Use as a Python Automation Library

You can directly import and automate batch resizing in your own Python scripts:

```python
from pathlib import Path
from filekit.image_utils import resize_image, batch_resize

# Resize a single image (maintains aspect ratio if height is omitted)
resize_image(
    input_path=Path("photo.jpg"),
    output_path=Path("resized_photo.jpg"),
    width=1200
)

# Batch resize an entire directory of photos
batch_resize(
    paths=["./raw_images"],
    output_dir=Path("./output_folder"),
    width=1080
)
```

---

## 🌐 How to Deploy to GitHub Pages (`github.io`)

Deploying your own version of this app to GitHub Pages takes less than 60 seconds:

1. **Push your code to GitHub**:
   ```bash
   git add .
   git commit -m "feat: launch responsive image resizer"
   git push origin main
   ```
2. **Enable Pages in Repository Settings**:
   - Go to your repository on [GitHub](https://github.com/sameer-ansari-dev/file-automation-kit).
   - Click **Settings** (top tab) → **Pages** (in the left sidebar).
   - Under **Build and deployment** → **Source**, choose **Deploy from a branch**.
   - Under **Branch**, select `main` and `/ (root)`.
   - Click **Save**.
3. **Enjoy your live site**:
   Within 1 minute, your tool is live at:  
   👉 **`https://sameer-ansari-dev.github.io/file-automation-kit/`**

---

## 📁 Repository Structure

```text
file-automation-kit/
│
├── index.html              # 🌐 Zero-server client-side web app for GitHub Pages
├── app.py                  # 🐍 Python Flask backend application
├── requirements.txt        # 📦 Python project dependencies
├── README.md               # 📖 Documentation and guides
│
├── filekit/                # ⚙️ Core Python automation library
│   ├── __init__.py
│   ├── core.py             # Logging, unique paths, and utilities
│   ├── image_utils.py      # Pillow Lanczos single & batch resizing
│   └── convert.py          # Data format converters
│
├── templates/              # 🎨 Flask Jinja templates
│   ├── index.html          # Responsive upload UI with anime mascot
│   └── result.html         # Success download UI with victory mascot
│
├── static/                 # 🖼️ Static assets
│   ├── favicon_io/         # Cross-platform favicons & webmanifest
│   ├── images/             # Screenshot previews
│   └── width-height-guide.png # Visual sizing guide modal
│
└── samples/                # 📂 Local upload & output storage
    ├── uploads/
    └── outputs/
```

---

## 🛠️ Tech Stack

- **Frontend**: HTML5 Canvas, Vanilla CSS3 (Custom Properties, Grid, Flexbox, Keyframe Animations), JavaScript ES6+
- **Backend**: Python 3.8+, Flask 3.1+, Werkzeug
- **Image Processing**: Pillow (PIL) with Lanczos interpolation & HTML5 Canvas High-Quality Downscaling
- **Hosting / Deploy**: GitHub Pages (Static Web) & WSGI / Gunicorn (Backend)

---

## 🗺️ Roadmap

- [x] Responsive layout for mobile, tablet, and desktop
- [x] Smooth 60fps micro-animations and interactions
- [x] Client-side offline engine for GitHub Pages hosting
- [x] Animated chibi anime mascot during resizing & celebration
- [ ] Drag-and-drop batch processing (resize multiple files simultaneously)
- [ ] Export format selector (WebP, AVIF, JPEG quality slider)
- [ ] Dark mode / Light mode toggle
- [ ] Desktop standalone application (.exe / .dmg)

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!  
Feel free to check the [issues page](https://github.com/sameer-ansari-dev/file-automation-kit/issues) or submit a Pull Request.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 👨‍💻 Author & Contact

Built with ❤️ by **Sameer Ansari**

- 🌟 Actively building open-source developer, web, and automation tools.
- 💼 Available for freelance, contract, and full-time Python & Web opportunities.
- 📬 Email: [sameeransarispidy4444@gmail.com](mailto:sameeransarispidy4444@gmail.com)
- 🐙 GitHub: [@sameer-ansari-dev](https://github.com/sameer-ansari-dev)

---

<div align="center">

⭐ **If you found this tool useful, please give it a Star on GitHub!** ⭐

</div>
