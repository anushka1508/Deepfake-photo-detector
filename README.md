# Deepfake-photo-detector
Core logic: detect_deepfake(image_path):
Reads image with cv2.imread, converts to grayscale, computes np.mean(gray).
Returns "Real Image ✅" if mean > 100, otherwise "Fake Image ❌". (Explicitly a dummy heuristic; not an ML model.)
