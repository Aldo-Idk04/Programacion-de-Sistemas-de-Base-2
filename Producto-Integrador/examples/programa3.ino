// Generado automaticamente por ArduinoEspanol
// Fuente: programa3.ard

#include <Wire.h>
#include <LiquidCrystal_I2C.h>

LiquidCrystal_I2C lcd(0x27, 16, 2);

int temperatura = 0;

void setup() {
  pinMode(13, OUTPUT);
  pinMode(8, OUTPUT);
  pinMode(A2, INPUT);
  lcd.init();
  lcd.backlight();
}

void loop() {
  for (int i1 = 0; i1 < 3; i1++) {
    digitalWrite(13, HIGH);
    delay(250);
    digitalWrite(13, LOW);
    delay(1000);
  }
  temperatura = analogRead(A2);
  lcd.clear();
  lcd.setCursor(0, 0);
  lcd.print("Temperatura actual:");
  lcd.setCursor(0, 1);
  lcd.print(temperatura);
  if (temperatura >= 30) {
    digitalWrite(8, HIGH);
    delay(2000);
    digitalWrite(8, LOW);
    digitalWrite(13, LOW);
  }
}
