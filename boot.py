from machine import Pin
from config import stateGPIO

con = Pin(stateGPIO, Pin.IN, Pin.PULL_UP)
if con.value() == 0:
    import tuning
    tuning.tuning()