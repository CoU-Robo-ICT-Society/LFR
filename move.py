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
        RightBackward.on()
        RightForward.off()
    else:
        RightBackward.off()
        RightForward.on()
    
    if speedLeft > MotorMaxSpeed:
        speedLeft = MotorMaxSpeed
    if speedRight > MotorMaxSpeed:
        speedRight = MotorMaxSpeed
    
    leftSpeedPin.duty(speedLeft)
    rightSpeedPin.duty(speedRight)