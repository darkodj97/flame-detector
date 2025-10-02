const int FLAME_PIN = A0;

void setup() {
  Serial.begin(9600);
}

void loop() {
  int value = 1023 - analogRead(FLAME_PIN);

  Serial.println(value);   // Sends values to python
  delay(100);              // every 100 ms
}
