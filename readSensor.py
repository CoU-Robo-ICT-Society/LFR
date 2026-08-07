def readSensor():
    detectedSensor = 0
    totalScore = 0
    
    # Cache global lists into local variables for faster CPU lookup
    _sensorValue = sensorValue 
    _sensorADCobj = sensorADCobj
    _threshold = threshold
    _sensorPositionScore = sensorPositionScore
    
    for i in range(sensorCount):
        _sensorValue[i] = 0 if _sensorADCobj[i].read() > _threshold[i] else 1
        totalScore += _sensorValue[i] * _sensorPositionScore[i];
        detectedSensor += _sensorValue[i];
    
    return _sensorValue, totalScore, detectedSensor