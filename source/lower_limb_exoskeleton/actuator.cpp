
#include "actuator.h"
#include "config.h"

bool ActuatorController::begin() {
    _enabled = false;
    return true;
}

bool ActuatorController::enable() {

    if (_enabled) return true;

    _hipServo.setPeriodHertz(Config::SERVO_FREQUENCY_HZ);
    _kneeServo.setPeriodHertz(Config::SERVO_FREQUENCY_HZ);
    _ankleServo.setPeriodHertz(Config::SERVO_FREQUENCY_HZ);

    const bool hipOk = _hipServo.attach(
        Config::HIP_SERVO_PIN,
        Config::SERVO_MIN_US,
        Config::SERVO_MAX_US
    );

    const bool kneeOk = _kneeServo.attach(
        Config::KNEE_SERVO_PIN,
        Config::SERVO_MIN_US,
        Config::SERVO_MAX_US
    );

    const bool ankleOk = _ankleServo.attach(
        Config::ANKLE_SERVO_PIN,
        Config::SERVO_MIN_US,
        Config::SERVO_MAX_US
    );

    if (!hipOk || !kneeOk || !ankleOk) {
        disable();
        return false;
    }

    _enabled = true;

    writeAngle(JointId::HIP, _hipAngle);
    writeAngle(JointId::KNEE, _kneeAngle);
    writeAngle(JointId::ANKLE, _ankleAngle);

    return true;
}

void ActuatorController::disable() {

    _hipServo.detach();
    _kneeServo.detach();
    _ankleServo.detach();

    _enabled = false;
}

bool ActuatorController::setJointAngle(
    JointId joint,
    float angleDeg
) {

    if (!_enabled || !isfinite(angleDeg)) {
        return false;
    }

    float minimum = 0;
    float maximum = 180;

    if (!limitsFor(joint, minimum, maximum)) {
        return false;
    }

    if (angleDeg < minimum || angleDeg > maximum) {
        return false;
    }

    writeAngle(joint, angleDeg);

    return true;
}

void ActuatorController::setAllNeutral() {

    if (!_enabled) return;

    setJointAngle(JointId::HIP, 90.0f);
    setJointAngle(JointId::KNEE, 90.0f);
    setJointAngle(JointId::ANKLE, 90.0f);
}

bool ActuatorController::isEnabled() const {
    return _enabled;
}

float ActuatorController::getCommandedAngle(
    JointId joint
) const {

    switch (joint) {

        case JointId::HIP:
            return _hipAngle;

        case JointId::KNEE:
            return _kneeAngle;

        case JointId::ANKLE:
            return _ankleAngle;

        default:
            return NAN;
    }
}

Servo* ActuatorController::servoFor(JointId joint) {

    switch (joint) {

        case JointId::HIP:
            return &_hipServo;

        case JointId::KNEE:
            return &_kneeServo;

        case JointId::ANKLE:
            return &_ankleServo;

        default:
            return nullptr;
    }
}

bool ActuatorController::limitsFor(
    JointId joint,
    float &minimum,
    float &maximum
) {

    switch (joint) {

        case JointId::HIP:
            minimum = Config::HIP_SERVO_MIN_DEG;
            maximum = Config::HIP_SERVO_MAX_DEG;
            return true;

        case JointId::KNEE:
            minimum = Config::KNEE_SERVO_MIN_DEG;
            maximum = Config::KNEE_SERVO_MAX_DEG;
            return true;

        case JointId::ANKLE:
            minimum = Config::ANKLE_SERVO_MIN_DEG;
            maximum = Config::ANKLE_SERVO_MAX_DEG;
            return true;

        default:
            return false;
    }
}

void ActuatorController::writeAngle(
    JointId joint,
    float angleDeg
) {

    Servo* servo = servoFor(joint);

    if (!servo) return;

    servo->write(static_cast<int>(lroundf(angleDeg)));

    switch (joint) {

        case JointId::HIP:
            _hipAngle = angleDeg;
            break;

        case JointId::KNEE:
            _kneeAngle = angleDeg;
            break;

        case JointId::ANKLE:
            _ankleAngle = angleDeg;
            break;

        default:
            break;
    }
}
