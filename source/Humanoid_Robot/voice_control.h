
#ifndef VOICE_CONTROL_H
#define VOICE_CONTROL_H

enum VoiceCommand {

    CMD_NONE,
    CMD_WALK,
    CMD_STOP,
    CMD_WAVE,
    CMD_HELLO,
    CMD_HANDS_UP,
    CMD_LOOK_LEFT,
    CMD_LOOK_RIGHT,
    CMD_HOME

};

void voiceBegin();

VoiceCommand readVoiceCommand();

#endif
