def control():
    error = (((sensorCount - 1) * 1000)/2) - (totalScore/detectedSensor)
    errorCumu = errorCumu + error;
    delError = error - prevError;
    prevError = error;
    
    pidSpeed = Kp * error + Ki * errorCumu + Kd * delError;
    
    speedLeft = MotorBaseSpeed + pidSpeed;
    speedRight = MotorBaseSpeed - pidSpeed;
    
    return speedLeft, speedRight