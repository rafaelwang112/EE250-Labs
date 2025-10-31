#Team Member Names: Rafael Wang (USC ID: 6189106477), Robert Fan (USC ID: 7072371273)
import time
import board
import digitalio
import busio
import adafruit_mcp3xxx.mcp3008 as MCP
from adafruit_mcp3xxx.analog_in import AnalogIn

def blink_500ms():
    for i in range (0,5): #500 ms intervals for 5 rounds
        led.value = True
        time.sleep(0.5)
        led.value=False
        time.sleep(0.5)

def read_light_sensor():
    for i in range (0, 50):
        light_value = light_channel.value #read raw value from channel 
        print (light_value)
        if light_threshold>light_value:
            print("dark\n")
        else:
            print("bright\n")
        time.sleep(0.1)

def blink_200ms():
    for i in range (0,4): #200 ms intervals for 4 rounds
        led.value = True
        time.sleep(0.2)
        led.value=False
        time.sleep(0.2)

def read_sound_sensor():
    for i in range(0,50):
        sound_value = sound_channel.value #read raw value from channel
        print(sound_value)
        
        if sound_value>sound_threshold:
            led.value=True
            time.sleep(0.1)
            led.value=False
        else:
            time.sleep(0.1)

PIN = board.D17 #LED connected to D17
led = digitalio.DigitalInOut(PIN) #create pin object
led.direction = digitalio.Direction.OUTPUT #set the pin to output

spi = busio.SPI(clock=board.SCK, MISO=board.MISO, MOSI=board.MOSI) #create connection
cs = digitalio.DigitalInOut(board.D8) #use D8 for cs
mcp = MCP.MCP3008(spi, cs) #create mcp3008 object

light_channel = AnalogIn(mcp, MCP.P0) #create channel for CH0, connected to light sensor
sound_channel = AnalogIn(mcp, MCP.P1) #create channel for CH1, connected to sound sensor
 
light_threshold = 30000
sound_threshold = 60000

while True:
    blink_500ms()
    read_light_sensor()
    blink_200ms()
    read_sound_sensor()
