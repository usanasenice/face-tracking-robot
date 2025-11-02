# Auto Face Tracker Project

### Phase 1 – Face Detection & Tracking
- Uses OpenCV to detect and track a human face via webcam.
- Tracks face position and sends commands (`L`, `R`, `U`, `D`) over serial to Arduino.

### Phase 2 – Stepper Motor Integration
- Arduino receives serial commands and moves stepper motors to follow face movement.
- Uses the Stepper library for motor control.

### 🧰 Hardware Used
- Arduino Uno
- 2 Stepper Motors (X & Y axes)
- L293D or ULN2003 Driver Modules
- USB Cable and Breadboard
- Webcam

### 🖥️ Software Setup
1. Install Python libraries:
   ```bash
   pip install opencv-python pyserial
