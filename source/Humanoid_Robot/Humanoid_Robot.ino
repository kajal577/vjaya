
#include "config.h"
#include "servo_control.h"
#include "walking.h"
#include "gestures.h"
#include "voice_control.h"

void setup() {
    Serial.begin(9600);

    voiceBegin();
    servoBegin();

    setHomePose();

    Serial.println("VJaYa Humanoid Robot Ready!");
}

void loop() {

    VoiceCommand command = readVoiceCommand();

    switch (command) {

        case CMD_WALK:
            walkOneCycle();
            break;

        case CMD_STOP:
            stopWalking();
            setHomePose();
            break;

        case CMD_WAVE:
            waveGesture();
            break;

        case CMD_HELLO:
            greetingGesture();
            break;

        case CMD_HANDS_UP:
            handsUpGesture();
            break;

        case CMD_LOOK_LEFT:
            lookLeft();
            break;

        case CMD_LOOK_RIGHT:
            lookRight();
            break;

        case CMD_HOME:
            setHomePose();
            break;

        default:
            break;
    }
}
