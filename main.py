from machine import Pin, PWM, ADC
from config import (
    sensorCount, sensorPins, sensorThreshold,
    Kp, Ki, Kd, MotorMaxSpeed, MotorBaseSpeed,
    leftForwardPin, leftBackwardPin, rightForwardPin, rightBackwardPin,
    leftSpeedPin as leftSpeedGPIO, rightSpeedPin as rightSpeedGPIO,
)

sensorPositionScore = [i * 1000 for i in range(sensorCount)]
sensorValue = [0] * sensorCount

sensorADCobj = []
for pin in sensorPins:
    adc = ADC(Pin(pin))
    adc.atten(ADC.ATTN_11DB)  # use full 0-3.3V input range on ESP32
    sensorADCobj.append(adc)

leftForward = Pin(leftForwardPin, Pin.OUT)
leftBackward = Pin(leftBackwardPin, Pin.OUT)
rightForward = Pin(rightForwardPin, Pin.OUT)
rightBackward = Pin(rightBackwardPin, Pin.OUT)

leftSpeedPin = PWM(Pin(leftSpeedGPIO), freq=1000)
rightSpeedPin = PWM(Pin(rightSpeedGPIO), freq=1000)

# PID state (must persist between loop iterations)
errorCumu = 0
prevError = 0


def readSensor():
    detectedSensor = 0
    totalScore = 0
    for i in range(sensorCount):
        sensorValue[i] = 0 if sensorADCobj[i].read() > sensorThreshold[i] else 1
        totalScore += sensorValue[i] * sensorPositionScore[i]
        detectedSensor += sensorValue[i]
    return sensorValue, totalScore, detectedSensor


def control(totalScore, detectedSensor):
    global errorCumu, prevError

    if detectedSensor == 0:
        # Line lost off one edge - keep steering the direction of the last known error
        error = prevError
    else:
        error = (((sensorCount - 1) * 1000) / 2) - (totalScore / detectedSensor)

    errorCumu += error
    delError = error - prevError
    prevError = error

    pidSpeed = Kp * error + Ki * errorCumu + Kd * delError

    speedLeft = MotorBaseSpeed + pidSpeed
    speedRight = MotorBaseSpeed - pidSpeed

    return speedLeft, speedRight


def move(speedLeft, speedRight):
    if speedLeft < 0:
        speedLeft = abs(speedLeft)
        leftBackward.on()
        leftForward.off()
    else:
        leftBackward.off()
        leftForward.on()

    if speedRight < 0:
        speedRight = abs(speedRight)
        rightBackward.on()
        rightForward.off()
    else:
        rightBackward.off()
        rightForward.on()

    speedLeft = min(speedLeft, MotorMaxSpeed)
    speedRight = min(speedRight, MotorMaxSpeed)

    leftSpeedPin.duty(int(speedLeft))
    rightSpeedPin.duty(int(speedRight))


while True:
    sensorValue, totalScore, detectedSensor = readSensor()
    speedLeft, speedRight = control(totalScore, detectedSensor)
    move(speedLeft, speedRight)