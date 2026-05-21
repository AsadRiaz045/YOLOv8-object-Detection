# 🎭 YOLOv8 Real-Time Mask & Object Detection App

A professional, interactive Web Application built using **Streamlit** and **YOLOv8** to perform real-time object detection on both **Images** and **Videos**. The app processes video inputs directly from memory chunks, ensuring zero permanent storage footprint on the host system.

---

## 🚀 Features
* **Dual Input Support:** Seamlessly switch between Image and Video detection using an interactive UI.
* **Direct Memory Streaming:** Videos are processed frame-by-frame direct from memory buffers and automatically cleared after processing.
* **Live Dynamic Rendering:** Detections, confidence scores, and bounding boxes are rendered live on screen.
* **Stop Action:** Users can instantly halt video stream processing at any point with a dedicated stop button.

---

## 🛠️ Tech Stack & Tools
* **AI Model:** YOLOv8 (Ultralytics)
* **Frontend/Framework:** Streamlit
* **Core Libraries:** OpenCV (cv2), Pillow (PIL), NumPy
* **Language:** Python 3.11

---

## ⚙️ Installation & Local Setup

Follow these quick steps to run the project locally on your machine:

### 1. Clone the Repository
```bash
git clone [https://github.com/AsadRiaz045/YOLOv8-object-Detection.git](https://github.com/AsadRiaz045/YOLOv8-object-Detection.git)
cd YOLOv8-object-Detection
2. Set Up Virtual Environment
PowerShell
python -m venv venv
.\venv\Scripts\Activate.ps1
3. Install Dependencies
Bash
pip install -r requirements.txt
4. Add Model Weights
Make sure to place your trained or pre-trained model weights file (yolov8n.pt or best.pt) directly into the root folder of this project.

5. Run the App
Bash
streamlit run app.py
📂 Project Structure
Plaintext
├── dataset/                  # Dataset folder (if applicable)
├── venv/                     # Python Virtual Environment (Ignored by Git)
├── app.py                    # Main Streamlit Application Source Code
├── yolov8n.pt                # YOLOv8 Model Weights File
├── requirements.txt          # Project Dependencies
└── README.md                 # Project Documentation
👤 Developer
Name: Asad Riaz

Profile: AsadRiaz045