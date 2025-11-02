import cv2
import serial
import time


arduino = serial.Serial('COM3', 9600, timeout=1)
time.sleep(2) 
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')


cap = cv2.VideoCapture(0)
frame_center_x = int(cap.get(3) / 2)
frame_center_y = int(cap.get(4) / 2)

print("Press 'q' to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
       
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        face_center_x = x + w // 2
        face_center_y = y + h // 2

     
        cv2.circle(frame, (face_center_x, face_center_y), 5, (255, 0, 0), -1)

        # Determine direction relative to frame center
        offset_x = face_center_x - frame_center_x
        offset_y = face_center_y - frame_center_y

        # Send commands to Arduino depending on face position
        if abs(offset_x) > 50:
            if offset_x > 0:
                arduino.write(b'R')  # Move Right
            else:
                arduino.write(b'L')  # Move Left

        if abs(offset_y) > 50:
            if offset_y > 0:
                arduino.write(b'D')  # Move Down
            else:
                arduino.write(b'U')  # Move Up

    # Draw frame center for reference
    cv2.circle(frame, (frame_center_x, frame_center_y), 5, (0, 0, 255), -1)

    cv2.imshow('Auto Face Tracker', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
arduino.close()
cv2.destroyAllWindows()
