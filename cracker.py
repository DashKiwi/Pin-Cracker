import time
import itertools
import keyboard

DIGITS = list(range(10))
NUM_DIGITS = 4
ATTEMPTS_PER_SECOND = 20
TYPE_INPUTS = True
COOLDOWN_SECONDS = 5

delay = 1 / ATTEMPTS_PER_SECOND

print(f"Starting in {COOLDOWN_SECONDS} seconds...")
time.sleep(COOLDOWN_SECONDS)

for combo in itertools.product(DIGITS, repeat=NUM_DIGITS):
    pin = ''.join(str(d) for d in combo)

    print("Trying:", pin)

    if TYPE_INPUTS:
        keyboard.write(pin)
        keyboard.press("enter")

    time.sleep(delay)
