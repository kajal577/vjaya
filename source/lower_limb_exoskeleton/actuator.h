
#pragma once

#include <Arduino.h>
#include <ESP32Servo.h>

enum class JointId : uint8_t {
    HIP = 0,
    KNEE,
    ANKLE
};

class ActuatorController {
public:
    bool begin();
    bool enable();
    void disable();

    bool setJointAngle(JointId joint, float angleDeg);
    void setAllNeutral();

    bool isEnabled() const;
    float getCommandedAngle(JointId joint) const;

private:
    Servo _hipServo;
    Servo _kneeServo;
    Servo _ankleServo;

    bool _enabled = false;

    float _hipAngle = 90.0f;
    float _kneeAngle = 90.0f;
    float _ankleAngle = 90.0f;

    Servo* servoFor(JointId joint);

    bool limitsFor(
        JointId joint,
        float &minimum,
        float &maximum
    );

    void writeAngle(JointId joint, float angleDeg);
};
