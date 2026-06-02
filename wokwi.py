from machine import Pin
from time import sleep, sleep_ms

# LED Pins
green_led = Pin(4, Pin.OUT)
yellow_led = Pin(5, Pin.OUT)
red_led = Pin(2, Pin.OUT)

# Push Button (GPIO15 -> GND)
button = Pin(15, Pin.IN, Pin.PULL_UP)

def all_off():
    green_led.off()
    yellow_led.off()
    red_led.off()

# Startup: all LEDs OFF
all_off()

while True:

    # Check Emergency Button
    if button.value() == 0:
        print("EMERGENCY")

        all_off()
        green_led.on()

        sleep(5)

        all_off()

        # Wait until button released
        while button.value() == 0:
            sleep_ms(10)

        continue

    # GREEN State
    print("GREEN")
    all_off()
    green_led.on()

    for _ in range(50):  # 5 seconds
        if button.value() == 0:
            break
        sleep(0.1)

    if button.value() == 0:
        continue

    # YELLOW State
    print("YELLOW")
    all_off()
    yellow_led.on()

    for _ in range(20):  # 2 seconds
        if button.value() == 0:
            break
        sleep(0.1)

    if button.value() == 0:
        continue

    # RED State
    print("RED")
    all_off()
    red_led.on()

    for _ in range(50):  # 5 seconds
        if button.value() == 0:
            break
        sleep(0.1)
