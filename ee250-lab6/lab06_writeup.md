# Lab 6

## Team Members
- Rafael Wang (USC ID: 6189106477)
- Robert Fan (USC ID: 7072371273)

## Reflection Question Answers

Answer for Q4.1:
git clone git@github.com:my-name/my-imaginary-repo.git
cd my-imaginary-repo
touch my_second_file.py
echo "print(\"Hello World\")" > my_second_file.py
git add my_second_file.py
git commit -m "Adding second file"
git push origin main

Answer for Q4.2:
Our workflow involved directly developing within Visual Studio Code on our VM, then using scp to copy the file over onto the RPi for testing. While this was an easy strategy for us to use, we could be more efficient in future labs by better taking advantage of git commands. This way, we could avoid transferring over a new file to the RPi each time and can just pull new changes directly onto the existing Python file. 

Answer for Q4.3:
There is a constant delay because the ultrasonicRead() function calls two other functions write_i2c_block() and read_identified_i2c_block(). The write_i2c_block has a sleep of 0.002 seconds, plus additional_waiting that may be set. Furthermore, read_identified_i2c_block() calls another helper function read_i2c_block() that also has a sleep of 0.002 seconds, plus additional_waiting. Combined, this 0.004 second delay amount (excluding any additional_waiting) is what causes the constant delay even after removing the 200 ms sleep from the starter code. The RPi uses I2C to communicate with the Atmega328P when it tries to read the ultrasonic ranger output.

Answer for Q4.4:
This conversions work as the GrovePi will do an ADC conversion (which involves quantizing samples and rounding it to the nearest number) that reads the Grove Rotary Angle Sensor's analog output voltage and converts it to a digital signal (integer from 0-1023) that the RPi then receives. The RPi cannot do this directly because it does not have any built-in analog pins. Thus, it requires an external ADC to convert the signals to digital so that it can handle such signals. 

Answer for Q4.5:
To debug this issue, the first thing to check is if I2C communication is enabled since the LCD is to be plugged into an I2C port. A helpful terminal command could be ls /dev/i2c-*, which lists all the device files for I2C busses. If no files are outputted, this suggests that I2C communication hasn't been enabled yet and would be the next step to debug the issue. Another issue could be the firmware version. To check this, the terminal command python grove_firmware_version_check.py could be run from within the Python sub-directory of the GrovePi directory. If the output is 255.255.255, this suggests that the firmware is a deprecated version or there are I2C problems, which may cause issues in not displaying the text. The next step to debug this issue could be ensuring that the firmware is up to date. 
