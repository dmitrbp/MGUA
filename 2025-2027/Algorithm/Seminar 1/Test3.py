import random
import keyboard

sum = 0
iter = 0
while not keyboard.is_pressed('esc'):
    iter += 1
    number = random.randint(0, 10)
    sum += number
    mid = sum / iter
    print(f'\riter = {iter}, mid = {mid}', end='', flush=True)
