#include <Arduino.h>

#include <StandardCplusplus.h>
#include <Ultrasonic.h>
#include <iostream>
#include <vector>

#define ECHO1 12
#define TRIG1 13
#define ECHO2 9
#define TRIG2 10

#define printt(str, var, dlim) \
    Serial.print(str); \
    Serial.print(var); \
    Serial.print(dlim)
;

std::vector<Ultrasonic*> ultrasonics =
{
    new Ultrasonic(TRIG1, ECHO1),
    new Ultrasonic(TRIG2, ECHO2),
};

void setup()
{
    Serial.begin(115200);
}


void loop()
{
    printt("", ultrasonics[0]->read(), ",");
    printt("", ultrasonics[1]->read(), "\n");

    delay(50);
}