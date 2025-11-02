from ultralytics import YOLO
import cv2

# Load your trained model
model = YOLO("/home/vivek/yolo_train/yolo_dataset/runs/detect/train/weights/best.pt")

# Open webcam (device 0)
cap = cv2.VideoCapture(2)

if not cap.isOpened():
    print("Error: Could not open webcam")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Failed to read frame")
        break

    # Run detection on the current frame
    results = model(frame)

    # results is a list, get the first result
    result = results[0]

    # Get image with boxes drawn
    img = result.plot()

    # Show the frame with detections
    cv2.imshow("Live YOLO Detection", img)

    # Exit on pressing 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()
