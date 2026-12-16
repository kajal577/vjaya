
#include "voice_control.h"
#include "config.h"

#include <SoftwareSerial.h>
#include <string.h>
#include <ctype.h>

SoftwareSerial voiceSerial(VOICE_RX_PIN, VOICE_TX_PIN);

char commandBuffer[32];

uint8_t bufferIndex = 0;

void voiceBegin() {

    voiceSerial.begin(VOICE_BAUD);

    commandBuffer[0] = '\0';
}

VoiceCommand decodeCommand(char *command) {

    for (int i = 0; command[i] != '\0'; i++) {

        command[i] = toupper((unsigned char)command[i]);
    }

    if (strcmp(command, "WALK") == 0)
        return CMD_WALK;

    if (strcmp(command, "STOP") == 0)
        return CMD_STOP;

    if (strcmp(command, "WAVE") == 0)
        return CMD_WAVE;

    if (strcmp(command, "HELLO") == 0)
        return CMD_HELLO;

    if (strcmp(command, "HANDS UP") == 0)
        return CMD_HANDS_UP;

    if (strcmp(command, "LOOK LEFT") == 0)
        return CMD_LOOK_LEFT;

    if (strcmp(command, "LOOK RIGHT") == 0)
        return CMD_LOOK_RIGHT;

    if (strcmp(command, "HOME") == 0)
        return CMD_HOME;

    return CMD_NONE;
}

VoiceCommand readVoiceCommand() {

    while (voiceSerial.available()) {

        char incoming = voiceSerial.read();

        if (incoming == '\n' || incoming == '\r') {

            if (bufferIndex == 0)
                continue;

            commandBuffer[bufferIndex] = '\0';

            VoiceCommand result = decodeCommand(commandBuffer);

            Serial.print("Received: ");
            Serial.println(commandBuffer);

            bufferIndex = 0;

            commandBuffer[0] = '\0';

            if (result != CMD_NONE)
                return result;
        }

        else if (isprint((unsigned char)incoming)) {

            if (bufferIndex < sizeof(commandBuffer) - 1) {

                commandBuffer[bufferIndex++] = incoming;
            }

            else {

                bufferIndex = 0;

                commandBuffer[0] = '\0';
            }
        }
    }

    return CMD_NONE;
}
