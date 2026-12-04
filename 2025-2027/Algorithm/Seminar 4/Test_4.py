def calculate_travel_time():
    # Ввод данных
    distance = float(input("Введите расстояние (км): "))
    speed = float(input("Введите среднюю скорость (км/ч): "))

    # Вычисление времени
    time = distance / speed
    part_hours = int(time)
    part_minutes = int(time * 60) % 60
    part_seconds = int(time * 3600) % 60

    # Вывод результата
    print(f"Время в пути: {time:.4f} час = "
          f"{part_hours:02d}:{part_minutes:02d}:{part_seconds:02d}")


# Запуск алгоритма
calculate_travel_time()