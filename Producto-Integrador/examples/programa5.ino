// Generado automaticamente por ArduinoEspanol
// Fuente: programa5.ard

#include <Servo.h>
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

Servo servo_D9;
LiquidCrystal_I2C lcd(0x27, 16, 2);

int luz = 0;
int humedad = 0;

void setup() {
  pinMode(A0, INPUT);
  pinMode(A3, INPUT);
  pinMode(9, OUTPUT);
  pinMode(10, OUTPUT);
  pinMode(13, OUTPUT);
  servo_D9.attach(9);
  lcd.init();
  lcd.backlight();
}

void loop() {
  lcd.clear();
  lcd.setCursor(0, 0);
  lcd.print("Estacion activa");
  for (int i1 = 0; i1 < 10; i1++) {
    luz = analogRead(A0);
    humedad = analogRead(A3);
    lcd.setCursor(0, 1);
    lcd.print(luz);
    if (luz < 300) {
      digitalWrite(13, HIGH);
      servo_D9.write(180);
    } else {
      digitalWrite(13, LOW);
      servo_D9.write(0);
    }
    if (humedad >= 700) {
      digitalWrite(10, HIGH);
      delay(500);
      digitalWrite(10, LOW);
    }
    delay(2000);
  }
  lcd.clear();
  lcd.setCursor(0, 0);
  lcd.print("Fin del ciclo");
}
