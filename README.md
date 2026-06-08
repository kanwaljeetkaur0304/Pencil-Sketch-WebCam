# ✏️ Pencil Sketch Webcam Filter

A real-time pencil sketch filter for your webcam, built with Python and OpenCV. Works with Zoom, Teams, Google Meet and OBS Studio.

## 📸 Demo
<!-- Add your screenshot or GIF here -->

## 🛠️ Built With
- Python 3
- OpenCV
- NumPy
- PyVirtualCam

## ⚙️ Setup & Installation

### 1. Clone the repo
```bash
git clone https://github.com/yourusername/Desk-Cam.git
cd Desk-Cam
```

### 2. Create virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install opencv-python numpy pyvirtualcam
```

### 4. Run the app
```bash
./run.sh
```
Or manually:
```bash
source venv/bin/activate
python3 sketch_app.py
```

## 🎥 Use in Zoom / Teams / Meet
1. Run the filter
2. Open OBS Studio → click **Start Virtual Camera**
3. In Zoom/Teams → Settings → Camera → select **OBS Virtual Camera**

## ⌨️ Controls
- Press **Q** to quit

## 📄 License
MIT
