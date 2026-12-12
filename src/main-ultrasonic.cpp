/**
 * @file main-ultrasonic.cpp
 * @brief Stream two ultrasonic distance readings over Serial as CSV
 *        (PlatformIO env: ultrasonic).
 *
 * Prints "<sensor1_cm>,<sensor2_cm>" every 50 ms at 115200 baud, ready for
 * src/logger.py to record.
 *
 * @author Christian Pedrigal
 */
#include <Arduino.h>

#include <StandardCplusplus.h>
#include <Ultrasonic.h>
#include <iostream>
#include <vector>

#define ECHO1 12
#define TRIG1 13
#define ECHO2 9
#define TRIG2 10

/// Print a label, a value, and a delimiter on one Serial line.
#define printt(str, var, dlim) \
    Serial.print(str); \
    Serial.print(var); \
    Serial.print(dlim)
;

/// The two HC-SR04 sensors (trigger, echo).
std::vector<Ultrasonic*> ultrasonics =
{
    new Ultrasonic(TRIG1, ECHO1),
    new Ultrasonic(TRIG2, ECHO2),
};

/** @brief Open Serial at 115200 baud. */
void setup()
{
    Serial.begin(115200);
}


/** @brief Print one CSV row of both distances (cm), then wait 50 ms. */
void loop()
{
    printt("", ultrasonics[0]->read(), ",");
    printt("", ultrasonics[1]->read(), "\n");

    delay(50);
}