<div align="center">

# File Automation Kit — Easy Image Resizer
**Instant • 100% Private • In-Browser & Completely Offline**

A beautiful, responsive, blazing-fast tool to resize images in one click — **your files never leave your device**.

[![Live Demo](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-2563eb?style=for-the-badge&logo=github)](https://sameer-ansari-dev.github.io/file-automation-kit/)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg?style=for-the-badge&logo=python)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

<br/>

👉 **[Try Live in Your Browser (No Install Needed)](https://sameer-ansari-dev.github.io/file-automation-kit/)**

<br/>

<img src="https://github.com/sameer-ansari-dev/file-automation-kit/blob/main/static/images/Resized_1.jpg" alt="Drag & drop interface" width="700"/>
<img src="https://github.com/sameer-ansari-dev/file-automation-kit/blob/main/static/images/Resized_2.jpg" alt="Success screen with preview" width="700"/>

</div>

### ✨ Highlights & Features
- 🚀 **100% Client-Side on GitHub Pages**: High-quality in-browser image resizing with zero server lag and zero upload overhead.
- 📱 **Fully Responsive Design**: Works seamlessly on mobile phones, tablets, laptops, and ultra-wide desktops.
- 🎨 **Silky 60fps Animations**: Micro-interactions, spring bounces, interactive presets, glowing drag & drop zone, and animated SVG success checkmarks.
- ⚡ **One-Click Presets**:
  - Instagram (1080px)
  - WhatsApp (800px)
  - Website (1200px)
  - Small (500px)
- 📐 **Smart Aspect Ratio**: Leave Height blank to automatically maintain your photo's proportions.
- 🔒 **Zero Tracking & 100% Private**: Your files never leave your computer or browser.
- 🐍 **Dual Support**: Use the live web app directly or run locally with Python Flask and Pillow's Lanczos resampling.

---

### 🌐 Deploying Live on GitHub Pages (`github.io`)

This repository is already configured to run live on GitHub Pages with 0 configuration:

1. Push the code to GitHub:
   ```bash
   git add .
   git commit -m "feat: responsive UI, animations, and github pages live site"
   git push origin main
   ```
2. In your GitHub repository:
   - Go to **Settings** → **Pages** (in the left sidebar).
   - Under **Build and deployment** → **Source**, choose **Deploy from a branch**.
   - Under **Branch**, select `main` and `/ (root)`.
   - Click **Save**.
3. Your site will be live within ~1 minute at:  
   **`https://sameer-ansari-dev.github.io/file-automation-kit/`**

---

### 💻 Local Python & Flask Setup

If you prefer to run the Python Flask backend locally:

```bash
git clone https://github.com/sameer-ansari-dev/file-automation-kit.git
cd file-automation-kit

# Create & activate virtual environment
python -m venv venv

# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the Flask app
python app.py
```
Open **`http://127.0.0.1:5000`** in your browser.

---

### 🛠️ Tech Stack
- **Web / Frontend**: HTML5 Canvas, Vanilla CSS3 (Custom Properties, Grid, Flexbox, Animations), JavaScript ES6+
- **Python Backend**: Python 3.8+, Flask 3.1, Pillow (PIL with Lanczos resampling)
- **Deployment**: GitHub Pages (Static hosting) & WSGI / Gunicorn ready

---

### 🗺️ Roadmap / Coming Soon
- [x] Responsive layout & smooth 60fps animations
- [x] In-browser client-side zero-server GitHub Pages deployment
- [ ] Batch processing (resize entire folders / multiple files at once)
- [ ] Direct WebP / AVIF export toggle
- [ ] Dark mode toggle
- [ ] Standalone desktop executables (.exe for Windows, .app for Mac)

---

### 👨‍💻 Author & Contact
Built with ❤️ by **Sameer Ansari**  
- Actively building open-source developer and automation tools.
- Open for freelance and full-time Python, Web, and Automation opportunities.
- 📬 Email: [sameeransarispidy4444@gmail.com](mailto:sameeransarispidy4444@gmail.com)

⭐ **Star this repository** if you found it useful!
