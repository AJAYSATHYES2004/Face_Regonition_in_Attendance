import cv2
import dlib
import numpy as np

# Initialize dlib face detector
detector = dlib.get_frontal_face_detector()

# Start video capture
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ Error: Could not access the camera.")
    exit()

while True:
    # Read frame from the video stream
    ret, frame = cap.read()

    # ✅ Ensure the frame is valid
    if not ret or frame is None or frame.size == 0:
        print("⚠️ Warning: Invalid frame, skipping...")
        continue

    # ✅ Resize frame for better performance
    frame = cv2.resize(frame, (640, 480))

    # ✅ Convert to 8-bit gray if not already
    if frame.dtype != np.uint8:
        frame = frame.astype(np.uint8)

    # ✅ Ensure 8-bit grayscale image format for dlib
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    try:
        # ✅ Detect faces
        rects = detector(gray_frame, 1)

        # Draw rectangles around detected faces
        for rect in rects:
            x, y, w, h = rect.left(), rect.top(), rect.width(), rect.height()
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        # Display the frame
        cv2.imshow("Face Detection", frame)

    except RuntimeError as e:
        print(f"❌ Error: {e}")

    # Break loop on 'q' key press
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()
