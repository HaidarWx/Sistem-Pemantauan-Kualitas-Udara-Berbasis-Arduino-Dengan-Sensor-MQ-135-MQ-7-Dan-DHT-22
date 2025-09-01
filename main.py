#include <Wire.h>
#include <LiquidCrystal_I2C.h>
LiquidCrystal_I2C lcd(0x27, 20, 4);
#include <DHT.h>
#define DHTPIN 7
#define DHTTYPE DHT22
DHT dht(DHTPIN, DHTTYPE);
#include "Arduino.h"
#define MQ7_PIN A1    
#define RLOAD 10.0
#include "MQ135.h"

MQ135 gasSensor = MQ135(A0);
int valCO2;
int sensorPin = A0;
int sensorValue = 0;

long RLMQ7 = 1000; 
long RoMQ7 = 3858.56; 

void setup() {
    lcd.init();
    lcd.backlight();
    dht.begin();
    Serial.begin(9600); 
}

String getCondition(float value, float low, float high) {
    if (value <= low) {
        return "AMN"; // Aman
    } else if (value > low && value <= high) {
        return "SDG"; // Sedang
    } else {
        return "BHY"; // Bahaya
    }
}
 
String getConditionHum(float value, float low, float high) {
    if (value <= low) {
        return "KRG"; // Kering
    } else if (value > low && value <= high) {
        return "AMN"; // Aman
    } else {
        return "LMB"; // Lembab
    }
}

String getConditionSuhu(float value, float low, float high) {
    if (value <= low) {
        return "DGN"; // Dingin
    } else if (value > low && value <= high) {
        return "AMN"; // Aman
    } else {
        return "PNS"; // Panas
    }
}

void loop() {

    float suhu = dht.readTemperature();
    float kelembapan = dht.readHumidity();


    float valCO2 = analogRead(A0);
    float VRLCO2 = valCO2*5.00/1024;
    float zero = gasSensor.getRZero();
    float ppmCO2 = gasSensor.getPPM();
   

    int valCO = analogRead(MQ7_PIN); 
    float VRLMQ7= valCO*5.00/1024;  
    float RsMQ7 = ( 5.00 * RLMQ7 / VRLMQ7 ) - RLMQ7;
    float ppmCO = 100 * pow(RsMQ7 / RoMQ7,-1.53); 
  

    String kondisiCO2 = getCondition(ppmCO2, 1000, 2000);
    String kondisiCO = getCondition(ppmCO, 10, 200);
    String kondisiSuhu = getConditionSuhu(suhu, 24.9, 28);
    String kondisiKelembapan = getConditionHum(kelembapan, 45, 65); 
    lcd.clear();

 
    lcd.setCursor(0, 0);
    lcd.print("CO2: ");
    lcd.print(ppmCO2);
    lcd.print(" PPM ");
    lcd.print("");
    lcd.print(kondisiCO2);

    lcd.setCursor(0, 1);
    lcd.print("CO : ");
    lcd.print(ppmCO);
    lcd.print(" PPM ");
    lcd.print(" ");
    lcd.print(kondisiCO);
 
    lcd.setCursor(0, 2);
    lcd.print("Temp: ");
    lcd.print(suhu);
    lcd.print(" C");
    lcd.print(" ");
    lcd.print(kondisiSuhu);

    lcd.setCursor(0, 3);
    lcd.print("Humidity: ");
    lcd.print(kelembapan);
    lcd.print("%");
    lcd.print(" ");
    lcd.print(kondisiKelembapan);
    
    delay(2000);
}
