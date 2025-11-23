import cv2
from deepface import DeepFace
import numpy as np

# Load OpenCV's face detector
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

cap = cv2.VideoCapture(0)

color_map = {
    'angry': (0, 0, 255),      # Red
    'happy': (0, 255, 0),      # Green
    'sad': (0, 255, 255),      # Yellow
    'neutral': (255, 255, 255),# White
    'surprise': (255, 0, 0),   # Blue
    'fear': (128, 0, 128),     # Purple
    'disgust': (0, 165, 255)   # Orange
}

print("Starting camera... Press 'q' to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    # Convert to grayscale for face detection
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 7, minSize=(100, 100))
    
    # If no face detected
    if len(faces) == 0:
        cv2.putText(frame, "No face", (30, 30), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 255), 2)
    
    # Process each detected face
    for (x, y, w, h) in faces:
        # Ensure face region is large enough for DeepFace (min 48x48)
        if w < 48 or h < 48:
            cv2.putText(frame, "Face too small", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 165, 255), 2)
            continue
        
        # Crop face region
        face_roi = frame[y:y+h, x:x+w]
        
        emotion = "analyzing..."
        rect_color = (255, 255, 255)

        try:
            # enforce_detection=False allows DeepFace to analyze the crop even if it's blurry
            result = DeepFace.analyze(face_roi, actions=['emotion'], enforce_detection=False)
            
            # Handle if result is a list (DeepFace updates sometimes change output format)
            if isinstance(result, list):
                result = result[0]
            
            emotion = result['dominant_emotion']
            
        except Exception as e:
            print(f"Error analyzing face: {e}")
            emotion = "N/A"

        # Get color based on emotion
        rect_color = color_map.get(emotion, (255, 255, 255))

        # Draw rectangle around face
        cv2.rectangle(frame, (x, y), (x+w, y+h), rect_color, 2)
        
        # Display emotion label above the rectangle
        cv2.putText(frame, f"{emotion}", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, rect_color, 2)
    
    cv2.imshow('Emotion Detection', frame)
    
    # Quit on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()