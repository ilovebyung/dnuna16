from ultralytics import YOLO
import cv2
import serial

arduino = serial.Serial('/dev/ttyUSB0', 9600)
# arduino = serial.Serial('/dev/ttyACM0', 9600)

# Load YOLO11n (nano) model
model = YOLO("yolo11n.pt")

# Open webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # --- YOLO inference (only detect 'person' class = 0) ---
    results = model.predict(frame, classes=[0], verbose=False)

    # --- Check if any persons detected ---
    person_detected = len(results[0].boxes) > 0

    if person_detected:
        arduino.write(b'L')  # Send 'L' for lamp
    else:
        arduino.write(b'M')  # Send 'M' for motor
        
    # --- Display ---
    annotated = results[0].plot()  # draws boxes if any
    cv2.imshow('Person Detection', annotated)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
