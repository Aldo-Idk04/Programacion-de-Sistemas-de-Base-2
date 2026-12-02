// Generado automaticamente por ArduinoEspanol
// Fuente: programa1.ard

int luz = 0;

void setup() {
  pinMode(13, OUTPUT);
  pinMode(A0, INPUT);
}

void loop() {
  digitalWrite(13, HIGH);
  delay(500);
  digitalWrite(13, LOW);
  luz = analogRead(A0);
  if (luz > 512) {
    digitalWrite(13, HIGH);
  } else {
    digitalWrite(13, LOW);
  }
}
