# --- WiFi Conf ---
ssid = ""
password = ""

# --- GPIO Conf ---
builtinLED = 2
stateGPIO = 5

# --- Sensor Conf ---
sensorCount = 6
sensorPins = [32, 33, 34, 35, 36, 39]             
sensorThreshold = [2048, 2048, 2048, 2048, 2048, 2048]

# --- Motor Driver Conf ---
leftForwardPin = 12
leftBackwardPin = 13
rightForwardPin = 14
rightBackwardPin = 15
leftSpeedPin = 25
rightSpeedPin = 26

# --- Main / PID Conf ---
Kp = 1
Ki = 3
Kd = 2
MotorMaxSpeed = 180
MotorBaseSpeed = 100