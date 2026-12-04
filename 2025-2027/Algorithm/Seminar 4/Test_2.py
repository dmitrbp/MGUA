def calculate_average():
    # Ввод трех чисел
    num1 = float(input("Введите первое число: "))
    num2 = float(input("Введите второе число: "))
    num3 = float(input("Введите третье число: "))

    # Вычисление среднего арифметического
    average_a = (num1 + num2 + num3) / 3

    # Вычисление среднего геометрического
    average_g = (num1 * num2 * num3) ** (1/3)

    # Вывод результата
    print(f"Среднее арифметическое: {average_a:.2f}")
    print(f"Среднее геометрическое: {average_g:.2f}")


# Запуск алгоритма
calculate_average()