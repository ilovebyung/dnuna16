const int relayPin = 6;

void setup() {
  pinMode(relayPin, OUTPUT);
  Serial.begin(9600);
}

void loop() {
  if (Serial.available()) {
    char command = Serial.read();

    if (command == 'L') {
      digitalWrite(relayPin, HIGH);  // Motor ON
    } else if (command == 'M') {
      digitalWrite(relayPin, LOW);   // Motor OFF
    }
  }
}
