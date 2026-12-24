#include <ArduinoJson.h>

//Note pins are not used yet.
const int pwmFL = 2;
const int pwmFR = 3;
const int pwmBL = 4;
const int pwmBR = 5;
const int pwmVL = 6;
const int pwmVR = 7;
const int pwmL1 = 8;
const int pwmL2 = 9;
const int pwmL3 = 10;
const int pwmSV = 11;
const int digA1 = 12;
const int digA2 = 13;

void configurePins(){
    pinMode(pwmFL, OUTPUT);
    pinMode(pwmFR, OUTPUT);
    pinMode(pwmBL, OUTPUT);
    pinMode(pwmBR, OUTPUT);
    pinMode(pwmVL, OUTPUT);
    pinMode(pwmVR, OUTPUT);
    pinMode(pwmL1, OUTPUT);
    pinMode(pwmL2, OUTPUT);
    pinMode(pwmL3, OUTPUT);
    pinMode(pwmSV, OUTPUT);
    pinMode(digA1, OUTPUT);
    pinMode(digA2, OUTPUT);
}

//Note needs edits after done testing.
void connectSerial(){
    Serial.begin(115200);
    //Serial.setTimeout(1000); Add after done testing.
}

String recieveString(){
    String rawInputs = Serial.readStringUntil('\n');
    rawInputs.trim();
    return rawInputs;
}

void deserializeInputs(String& inputFile, JsonDocument& finalData){
    DeserializationError error = deserializeJson(finalData, inputFile);
    if(error){
        //Add something here eventually.
    }
}

//Note this function is only useful for initial testing.
void ledOn(){
    digitalWrite(digA2, HIGH);
}

//Note this function is only useful for initial testing.
void ledOff(){
    digitalWrite(digA2, LOW);
}

//Note Most events will happen in this function.
void interpretInputs(JsonDocument& data){
    float leftX = data["left_x"];
    float leftY = data["left_y"];
    int aButton = data["a_button"];
    int bButton = data["b_button"];
    //Note remove the following few lines once finished with inital testing.
    if(aButton == 1){
        ledOn();
    }
    else{
        ledOff();
    }
}

void setup(){
    configurePins();
    connectSerial();
}

void loop(){
    if(Serial.available() > 0){
        String Inputs = recieveString();
        if(Inputs.length() > 0){
            JsonDocument finalData;
            deserializeInputs(Inputs, finalData);
            Inputs = "";
            interpretInputs(finalData);
        }
    }
}