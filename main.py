from config import stateGPIO, sensorCount, Kp, Ki, Kd, MotorMaxSpeed, MotorBaseSpeed

from readSensor import readSensor
from control import control
from tuning import tuning
from move import move

from machine import Pin, PWM, ADC

sensorThreshold = []
sensorPositionScore = [i for i in range(0, (sensorCount - 1) * 1000+1, 1000)]
sensorValue = [None] * sensorCount
sensorPins = []
sensorADCobj = [ADC(pin) for pin in sensorPins]


leftForward = Pin(0, Pin.OUT)
leftBackward = Pin(0, Pin.OUT)
rightForward = Pin(0, Pin.OUT)
rightBackward = Pin(0, Pin.OUT)

leftSpeedPin = PWM(Pin(0), freq=1000)
rightSpeedPin = PWM(Pin(0), freq=1000)

con = Pin(stateGPIO, Pin.IN, Pin.PULL_UP)

while True:

    if con.value() == 0:
        tuning.tuning()

    else:
        _sensorValue, totalScore, detectedSensor = readSensor()
        speedLeft, speedRight = control()
        move(speedLeft, speedRight)