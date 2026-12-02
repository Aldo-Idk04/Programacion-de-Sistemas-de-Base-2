// Generado automaticamente por ArduinoEspanol
// Fuente: programa2.ard

#include <Servo.h>

Servo servo_D9;

int pulsador = 0;

void setup() {
  pinMode(9, OUTPUT);
  pinMode(6, OUTPUT);
  pinMode(7, OUTPUT);
  pinMode(A1, INPUT_PULLUP);
  servo_D9.attach(9);
}

void loop() {
  servo_D9.write(0);
  delay(500);
  servo_D9.write(90);
  delay(500);
  pulsador = analogRead(A1);
  if (pulsador < 512) {
    digitalWrite(6, HIGH);
  } else {
    digitalWrite(7, LOW);
  }
}
