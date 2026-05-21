import streamlit as st
from ultralytics import YOLO
from PIL import Image
import numpy as np
import cv2
import os

# --- Streamlit Configuration ---
st.set_page_config(page_title="YOLOv8 Mask Detection", layout="centered")
st.title("YOLOv8 Mask Detection App")
st.write("Upload an Image or a Video to detect people with and without masks.")

# --- Load the Trained YOLOv8 Model ---
# --- Load the Trained YOLOv8 Model ---
# FIX: Hum ne @st.cache_resource hata dia taakay yeh bilkul fresh file read kray
def load_yolo_model():
    model_path = 'yolov8n.pt' 
    if os.path.exists(model_path):
        return YOLO(model_path)
    else:
        st.error(f"Model file '{model_path}' not found! Please place your trained 'yolov8n.pt' file in this folder.")
        return None

model = load_yolo_model()

if model is not None:
    # Input type select krne k liye option
    input_type = st.radio("Select Input Type:", ("Image", "Video"))

    # ==================== IMAGE DETECTION ====================
    if input_type == "Image":
        uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

        if uploaded_file is not None:
            image = Image.open(uploaded_file)
            st.image(image, caption="Uploaded Image", use_container_width=True)
            st.write("Detecting...")

            # Model Prediction
            results = model.predict(source=image, save=False, conf=0.5)

            for r in results:
                im_array = r.plot()  
                im_pil = Image.fromarray(im_array[..., ::-1])  # BGR to RGB conversion
                st.image(im_pil, caption="Image with Detections", use_container_width=True)
            st.success("Detection complete!")

    # ==================== DIRECT VIDEO DETECTION (NO PERMANENT SAVE) ====================
    elif input_type == "Video":
        uploaded_video = st.file_uploader("Choose a video...", type=["mp4", "avi", "mov"])

        if uploaded_video is not None:
            st.write("Processing Uploaded Video Direct from Memory...")
            
            # Video bytes ko temporary buffer mein write krna bina disk par permanent save kiye
            video_bytes = uploaded_video.read()
            buffer_path = "temp_video_buffer.mp4"
            
            with open(buffer_path, "wb") as f:
                f.write(video_bytes)
            
            # OpenCV k zariye video stream open krna
            vf = cv2.VideoCapture(buffer_path)
            frame_placeholder = st.empty()
            
            # User k liye stop button
            stop_button = st.button("Stop Processing")
            
            # Frame-by-frame processing loop
            while vf.isOpened() and not stop_button:
                ret, frame = vf.read()
                if not ret:
                    break  # Video khatam ho gayi
                
                # YOLOv8 live frame par prediction kray ga
                results = model.predict(source=frame, conf=0.5, verbose=False)
                res_plotted = results[0].plot()
                
                # Convert BGR to RGB for Streamlit display
                res_rgb = cv2.cvtColor(res_plotted, cv2.COLOR_BGR2RGB)
                
                # Live image placeholder ko naye frame se update krna
                frame_placeholder.image(res_rgb, channels="RGB", use_container_width=True)
            
            # Video stream close krna
            vf.release()
            
            # Processing khatam hotay hi temporary buffer ko memory se delete krna
            if os.path.exists(buffer_path):
                os.remove(buffer_path)
                
            st.success("Direct video processing complete!")

else:
    st.warning("App cannot run without loading the YOLO model.")