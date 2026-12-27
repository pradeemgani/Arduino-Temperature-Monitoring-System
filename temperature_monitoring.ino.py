#include <LiquidCrystal.h>

// LCD pins
LiquidCrystal lcd(7, 6, 5, 4, 3, 2);

// TMP36 sensor pin
int tempPin = A0;

// LEDs
int greenLED = 13;
int yellowLED = 12;
int redLED = 11;
void setup() {

lcd.begin(16,2);

  pinMode(greenLED, OUTPUT);
  pinMode(yellowLED, OUTPUT);
  pinMode(redLED, OUTPUT);

  Serial.begin(9600);

  lcd.print("Temp Monitor");
  delay(2000);
  lcd.clear();
}

void loop() {
 // Read sensor value
  int sensorValue = analogRead(tempPin);

  // Convert to voltage
  float voltage = sensorValue * (5.0 / 1023.0);

  // Convert to temperature
  float temperature = (voltage - 0.5) * 100; 

// LCD displays only temperature
  lcd.setCursor(0,0);
  lcd.print("Temperature:");
  lcd.setCursor(0, 1);
  lcd.print(temperature);
  lcd.print((char)223);
  lcd.print("C   ");

  // LOW TEMPERATURE
  if (temperature < 25) {

    digitalWrite(greenLED, HIGH);
    digitalWrite(yellowLED, LOW);
    digitalWrite(redLED, LOW);

    Serial.print("Temperature: ");
    Serial.print(temperature);
    Serial.println(" C");
    Serial.println("STATUS: LOW TEMP");
  }

  // MEDIUM TEMPERATURE
  else if (temperature >= 25 && temperature < 35) {

    digitalWrite(greenLED, LOW);
    digitalWrite(yellowLED, HIGH);
     digitalWrite(redLED, LOW);


    Serial.print("Temperature: ");
    Serial.print(temperature);
    Serial.println(" C");
    Serial.println("STATUS: MEDIUM TEMP");
  }

  // HIGH TEMPERATURE
  else {

    digitalWrite(greenLED, LOW);
    digitalWrite(yellowLED, LOW);
    digitalWrite(redLED, HIGH);

    Serial.print("Temperature: ");
    Serial.print(temperature);
    Serial.println(" C");
    Serial.println("STATUS: HIGH TEMP");
  }

  Serial.println("----------------");

  delay(1000);
}
