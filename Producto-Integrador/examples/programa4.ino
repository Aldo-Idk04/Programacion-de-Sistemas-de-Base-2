// Generado automaticamente por ArduinoEspanol
// Fuente: programa4.ard

void setup() {
  pinMode(11, OUTPUT);
  pinMode(12, OUTPUT);
  pinMode(13, OUTPUT);
}

void loop() {
  for (int i1 = 0; i1 < 5; i1++) {
    digitalWrite(11, HIGH);
    delay(3000);
    digitalWrite(11, LOW);
    digitalWrite(12, HIGH);
    delay(1000);
    digitalWrite(12, LOW);
    digitalWrite(13, HIGH);
    delay(3000);
    digitalWrite(13, LOW);
    delay(500);
  }
  digitalWrite(11, LOW);
  digitalWrite(12, LOW);
  digitalWrite(13, LOW);
}
