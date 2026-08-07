from machine import Pin
from config import updateGPIO
con = Pin(updateGPIO, Pin.IN, Pin.PULL_UP)
if con.value() == 0:
    import tuning
    tuning.tuning()