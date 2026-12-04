import time
import keyboard

i = 0
while not keyboard.is_pressed('Esc'):
    i += 1
    print(f'Кладем заготовку № {i}')
    time.sleep(2)
    print('Подводим шлифовальный круг')
    time.sleep(2)
    print('Шлифуем заготовку')
    time.sleep(3)
    print('Выталкиваем готовую деталь')
    time.sleep(1)
