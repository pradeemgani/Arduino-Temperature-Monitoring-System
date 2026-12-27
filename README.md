# Arduino-Based Temperature Monitoring System

## Project Overview
This project implements a temperature monitoring system using an Arduino Uno and a TMP36 temperature sensor. The system measures temperature in real time, displays readings on a 16×2 LCD, and indicates temperature levels using three LEDs.

## Components Used
- Arduino Uno
- TMP36 Temperature Sensor
- 16×2 LCD Display
- Green LED
- Yellow LED
- Red LED
- Breadboard
- Resistors
- Jumper Wires

## Pin Connections

| Component | Arduino Pin |
|---|---|
| TMP36 Output | A0 |
| LCD RS | 7 |
| LCD Enable | 6 |
| LCD D4 | 5 |
| LCD D5 | 4 |
| LCD D6 | 3 |
| LCD D7 | 2 |
| Green LED | 13 |
| Yellow LED | 12 |
| Red LED | 11 |

## Working Principle

1. The TMP36 sensor measures the surrounding temperature.
2. Arduino reads the analog sensor value through pin A0.
3. The analog value is converted into voltage and then temperature in Celsius.
4. The temperature is displayed on the 16×2 LCD.
5. LEDs indicate the temperature range.

## Temperature Indication

| Temperature Range | LED | Status |
|---|---|---|
| Below 25°C | Green | Low Temperature |
| 25°C – 34.99°C | Yellow | Medium Temperature |
| 35°C and above | Red | High Temperature |

## Software and Tools
- Arduino IDE
- TinkerCAD Circuits
- Embedded C/C++ (Arduino)

## Project Files
- `Code/temperature_monitoring.ino` – Arduino source code.
- `Images/Circuit_Diagram.png` – Circuit diagram.
- `Video/Temperature_Monitoring.mp4` – Simulation demonstration.

## Simulation
TinkerCAD Simulation Link: [https://www.tinkercad.com/things/aRPdfxWDKE2-temperature-monitoring]

## Project Outcome
Successfully developed a temperature monitoring system that measures temperature, displays real-time readings, and provides visual temperature-level indications using LEDs.

Programming Language: Arduino C++
