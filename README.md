# Real-Time Face and Eye Detection using OpenCV

## About the Project
This is a beginner-level Computer Vision project developed using Python and OpenCV. It detects human faces and eyes in real time through a webcam using Haar Cascade classifiers.

## Technologies Used
- Python
- OpenCV
- NumPy
- Haar Cascade Classifier

## Features
- Real-time webcam capture
- Face detection
- Eye detection
- Region of Interest (ROI) extraction
- Face and eye bounding boxes

## Concepts Learned
- Image processing
- Video capture using OpenCV
- Grayscale image conversion
- Haar Cascade classification
- `detectMultiScale()`
- ROI extraction
- Drawing rectangles using OpenCV

## Project Workflow
1. Capture video from the webcam.
2. Convert each frame into grayscale.
3. Detect faces using the Haar Cascade classifier.
4. Extract each detected face region (ROI).
5. Detect eyes within the face region.
6. Draw bounding boxes around detected faces and eyes.

## Installation

Clone the repository:

```bash
git clone https://github.com/biyajomon11/real-time-face-eye-detection.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python face_eye_detection.py
```

Press `ESC` to exit the webcam window.

## Future Improvements
- Face recognition
- Improved detection under different lighting conditions
- Deep-learning-based face detection

## Author
Biya Jomon

GitHub: https://github.com/biyajomon11

