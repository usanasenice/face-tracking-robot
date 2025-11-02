#include <Stepper.h>
#define STEPS 200  
Stepper stepperX(STEPS, 8, 9, 10, 11); 
Stepper stepperY(STEPS, 4, 5, 6, 7);  
void setup() {
  Serial.begin(9600);
  stepperX.setSpeed(30);
  stepperY.setSpeed(30);
}
void loop() {
  if (Serial.available()) {
    char command = Serial.read();
    switch (command) {
      case 'L': 
        stepperX.step(-10);
        break;
      case 'R': 
        stepperX.step(10);
        break;
      case 'U': 
        stepperY.step(10);
        break;
      case 'D': 
        stepperY.step(-10);
        break;
    }
  }
}
