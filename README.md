# Arduino Flame Sensor with Python Live Graph

## Showcase
https://www.youtube.com/watch?v=mHO8izrK7o0

## Description
This project demonstrates how to connect an Arduino Mega with a KY-026 flame sensor and visualize its data in real-time using Python. The Arduino reads values from the sensor and sends them over serial communication, while Python receives the data and plots it live.

## Components
- Arduino Mega
- KY-026 Flame Sensor
- USB Cable

To see how to wire the flame sensor to Arduino, check the PDF in this repository: [Flame_Sensor_Wiring_Table.pdf](Flame_Sensor_Wiring_Table.pdf)

## Requirements
Before running the Python script, make sure to install the required dependencies inside your project directory:

```
pip install matplotlib pyserial
```

## How to Run
1. Upload the Arduino code (`flame.ino`) to your Arduino Mega.  
2. Close the Arduino IDE Serial Monitor if it is open (Python needs exclusive access to the port).  
3. Run the Python script from the command line in your project directory:

```
python flame_plot.py
```

This will open a live graph window that updates with sensor values every 0.5 seconds.
