from machine import Pin, PWM, ADC
import time

class Driver:
    def __init__(self):
        self.pwmPinFR = Pin(21, Pin.OUT)
        self.inFR1 = Pin(20, Pin.OUT)
        self.inFR2 = Pin(19, Pin.OUT)

        self.pwmPinFL = Pin(10)
        self.inFL1 = Pin(11, Pin.OUT)
        self.inFL2 = Pin(12, Pin.OUT)

        self.pwmPinBR = Pin(6)
        self.inBR1 = Pin(7, Pin.OUT)
        self.inBR2 = Pin(8, Pin.OUT)

        self.pwmPinBL = Pin(2)
        self.inBL1 = Pin(3, Pin.OUT)
        self.inBL2 = Pin(4, Pin.OUT)


        self.pwmFR = PWM(self.pwmPinFR, freq = 1000, duty_u16 = 8192)
        self.pwmFL = PWM(self.pwmPinFL, freq = 1000, duty_u16 = 8192)
        self.pwmBR = PWM(self.pwmPinBR, freq = 1000, duty_u16 = 8192)
        self.pwmBL = PWM(self.pwmPinBL, freq = 1000, duty_u16 = 8192)

        self.led = Pin("LED", Pin.OUT)
        self.led.on()

        for _ in range(3):
            self.motors_pos(1)
            self.motors_neg(0)
            time.sleep(0.1)
            self.motors_pos(0)
            time.sleep(0.1)
        
    def motors_pos(self, value):
        self.inFR1.value(value)
        self.inFL2.value(value)
        self.inBR1.value(value)
        self.inBL2.value(value)
    
    def motors_neg(self, value):
        self.inFR2.value(value)
        self.inFL1.value(value)
        self.inBR2.value(value)
        self.inBL1.value(value)

    def drive(self, FR,FL,BR,BL):
        self.motors_pos(1)
        self.motors_neg(0)
        self.pwmFR.duty_u16(int(65535*FR))
        self.pwmFL.duty_u16(int(65535*FL))
        self.pwmBR.duty_u16(int(65535*BR))
        self.pwmBL.duty_u16(int(65535*BL))
    
    def forward(self):
        self.drive(1, 1, 1, 1)

    def test_forward(self):
        self.drive(0.75, 0.75, 0.75, 0.75)
        time.sleep(0.3)
        self.hard_stop()
    
    def stop(self):
        self.drive(0, 0, 0, 0)
    
    def hard_stop(self):
        self.drive(0, 0, 0, 0)
        self.motors_pos(0)
        self.motors_neg(0)