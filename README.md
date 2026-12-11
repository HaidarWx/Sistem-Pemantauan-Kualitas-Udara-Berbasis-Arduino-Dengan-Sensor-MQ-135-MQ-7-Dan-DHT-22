# Arduino-Based Air Quality Monitoring System

An Arduino microcontroller project for real-time indoor air quality monitoring, displaying Carbon Dioxide ($CO_2$), Carbon Monoxide ($CO$), temperature, and relative humidity on a 20x4 I2C LCD screen.

> **Note:** This repository contains an early prototype sketch. Threshold values and sensor calibration constants (especially $R_0$ for the MQ-7 and $R_{Zero}$ for the MQ-135) are experimental and require recalibration in your testing environment for reliable accuracy.

---

## Key Features
* **Multi-Parameter Monitoring:** Measures $CO_2$ concentration (PPM), $CO$ concentration (PPM), air temperature ($^\circ\text{C}$), and relative humidity (%).
* **Automatic Status Indicators:** Classifies each parameter into three status levels (Safe, Moderate, and Danger/Extreme).
* **Local Display:** Shows all sensor readings and their status codes simultaneously on a 20x4 character LCD with an I2C interface.

---

## Hardware Components
* **Microcontroller:** Arduino Uno / Nano (or compatible AVR board)
* **$CO_2$ Gas Sensor:** MQ-135 module
* **$CO$ Gas Sensor:** MQ-7 module
* **Temperature & Humidity Sensor:** DHT22 (AM2302)
* **Display:** 20x4 LCD with I2C backpack (default address `0x27`)
* Jumper wires and breadboard / PCB

---

## Pin Configuration (Wiring)

| Component | Module Pin | Arduino Pin | Notes |
| :--- | :--- | :--- | :--- |
| **MQ-135** | `A0` | `A0` | Analog reading for $CO_2$ level |
| **MQ-7** | `A0` | `A1` | Analog reading for $CO$ level |
| **DHT22** | `DATA` | `D7` | Digital reading for temperature & humidity |
| **20x4 I2C LCD** | `SDA` | `A4` | I2C serial data |
| **20x4 I2C LCD** | `SCL` | `A5` | I2C serial clock |
| **All Modules** | `VCC` / `GND` | `5V` / `GND` | Main power supply |

---

## Parameter Status Indicators

The system displays a 3-letter status code on the right side of the LCD based on the following thresholds:

### 1. Gas Levels ($CO_2$ & $CO$)
* **`AMN` (Safe):** $CO_2 \le 1000\text{ PPM}$ | $CO \le 10\text{ PPM}$
* **`SDG` (Moderate):** $CO_2\ 1001 - 2000\text{ PPM}$ | $CO\ 11 - 200\text{ PPM}$
* **`BHY` (Danger):** $CO_2 > 2000\text{ PPM}$ | $CO > 200\text{ PPM}$

### 2. Air Temperature
* **`DGN` (Cold):** $\le 24.9^\circ\text{C}$
* **`AMN` (Safe):** $25.0^\circ\text{C} - 28.0^\circ\text{C}$
* **`PNS` (Hot):** $> 28.0^\circ\text{C}$

### 3. Air Humidity
* **`KRG` (Dry):** $\le 45\%$
* **`AMN` (Safe):** $46\% - 65\%$
* **`LMB` (Humid):** $> 65\%$

---

## Library Dependencies
Make sure the following libraries are installed in the Arduino IDE before compiling and uploading:
1. `Wire` (Built into Arduino IDE)
2. `LiquidCrystal_I2C` by Frank de Brabander
3. `DHT sensor library` by Adafruit
4. `MQ135` by GeorgK

---

## How to Use
1. Wire all components according to the **Pin Configuration** table.
2. Open the `.ino` file in the **Arduino IDE**.
3. Ensure all required libraries are installed via the **Library Manager**.
4. Select the matching **Board** and **Port**, then click **Upload**.
5. Wait around 1–2 minutes for the heater elements on the MQ series sensors to warm up before relying on the LCD readings.

---

## Limitations & Future Improvements
* **Sensor Calibration:** MQ series sensors need a 24–48 hour burn-in / pre-heating period to get a stable clean-air resistance value ($R_0$).
* **MQ-7 Heating Cycle:** Accurate MQ-7 readings typically require cycling the heater voltage (5V and 1.4V) per the datasheet, whereas this setup uses a constant 5V supply.
* **Environmental Compensation:** MQ-135 PPM readings are not yet temperature- and humidity-compensated using the DHT22 data.
