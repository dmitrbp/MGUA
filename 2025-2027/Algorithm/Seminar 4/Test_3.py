def currency_converter():
    # Ввод данных
    amount = float(input("Введите сумму для конвертации: "))
    exchange_rate = float(input("Введите курс обмена: "))
    currency_name = input("Введите название валюты: ")

    # Конвертация
    converted_amount = amount * exchange_rate

    # Вывод результата
    print(f"{amount} {currency_name} по курсу {exchange_rate} = {converted_amount:.2f} руб.")


# Запуск алгоритма
currency_converter()