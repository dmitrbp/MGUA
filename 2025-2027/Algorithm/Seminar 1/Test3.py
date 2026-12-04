import random
import keyboard
import time

sum = 0
iter = 0
# while not keyboard.is_pressed('esc'):
while iter < 1000:
    iter += 1
    number = random.randint(0, 10)
    sum += number
    mid = sum / iter
    print(f'\riter = {iter}, mid = {mid}', end='', flush=True)
    time.sleep(0.01)
