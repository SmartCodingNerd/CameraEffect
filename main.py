import cv2 
import numpy
import math

import cv2

# 1. Initialize the camera (0 is usually the default built-in webcam)
cap = cv2.VideoCapture(0)

# Check if the webcam opened correctly
if not cap.isOpened():
    print("Error: Could not open video stream.")
    exit()

print("Camera started. Press 'q' to exit.")

# 2. Loop to continuously grab frames
while True:
    # Capture frame-by-frame
    # 'ret' is a boolean (True if frame read successfully)
    # 'frame' is the actual image array
    ret, frame = cap.read()
    FlipFrame = cv2.flip(frame,1)
    Gray = cv2.cvtColor(FlipFrame,cv2.COLOR_BGR2GRAY)
    Blurred = cv2.medianBlur(Gray, 5)
    edges = cv2.adaptiveThreshold(
        Blurred,255,cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY_INV , 9 , 5
    )
    if not ret:
        print("Error: Can't receive frame. Exiting...")
        break

    # 3. Display the resulting live frame
    cv2.imshow('Live Camera Feed', edges)

    # 4. Stop the loop if the 'q' key is pressed
    # 0xFF masks the input to get the correct character code
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# 5. Clean up and release resources when done
cap.release()
cv2.destroyAllWindows()
