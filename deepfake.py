import tkinter as tk
from tkinter import filedialog, Label
from PIL import Image, ImageTk
import numpy as np
import cv2

# Dummy detection function (replace with ML model)
def detect_deepfake(image_path):
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Simple logic (for demo only)
    if np.mean(gray) > 100:
        return "Real Image ✅"
    else:
        return "Fake Image ❌"

# Upload and detect
def upload_image():
    file_path = filedialog.askopenfilename()
    
    if file_path:
        img = Image.open(file_path)
        img = img.resize((250, 250))
        img_tk = ImageTk.PhotoImage(img)

        panel.config(image=img_tk)
        panel.image = img_tk

        result = detect_deepfake(file_path)
        result_label.config(text=result)

# UI Setup
root = tk.Tk()
root.title("Deepfake Detection Tool")
root.geometry("400x400")

tk.Label(root, text="Deepfake Detector", font=("Arial", 14)).pack(pady=10)

tk.Button(root, text="Upload Image", command=upload_image).pack(pady=10)

panel = Label(root)
panel.pack()

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)

root.mainloop()