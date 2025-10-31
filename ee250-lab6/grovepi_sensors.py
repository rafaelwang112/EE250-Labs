#Team Member Names: Rafael Wang, Robert Fan
import sys
sys.path.append('~/Dexter/GrovePi/Software/Python')
import time
import grovepi
from grove_rgb_lcd import *

# Grove Ultrasonic Ranger connected to digital port 2
ultrasonic_ranger = 2
# potentiometer connected to analog port A0 as input
potentiometer = 0
grovepi.pinMode(potentiometer,"INPUT")

# clear lcd screen  before starting main loop
setText("")

while True:
  try:
    distance_val = grovepi.ultrasonicRead(ultrasonic_ranger) #reading the distance value form the ranger

    threshold_val = grovepi.analogRead(potentiometer) #reading threshold value from pot

    if distance_val<threshold_val: #for when object is present
      LCD_print_1 = str(threshold_val)+"cm OBJ PRES" #formatting first line
      LCD_print_1 = LCD_print_1.rjust(15) #using a right adjust so the OBJ PRES text is always in the same position
    else: #for when object is not present
      LCD_print_1 = str(threshold_val)+"cm " #formatting first linne
      LCD_print_1 = LCD_print_1.rjust(7)
      LCD_print_1 = LCD_print_1 + " "*9 #writing blank text to the positions where OBJ PRES existed in the distance_val<threshold_val case
    LCD_print_2 = str(distance_val)+"cm" #formatting second line
    LCD_print_2 = LCD_print_2.rjust(6)
    setText_norefresh(LCD_print_1+"\n" + LCD_print_2) #printing to LCD
    
  except IOError:
    print("Error")
  
  time.sleep(0.2)