while True:
    number = input("Введіть число: ")
    if number.isdigit():
        number = int(number)
        print("Таблиця множення: ")
        for i in range(1, number + 1):
            for j in range(1, number + 1):
                print(i * j, end=" ")
            print()
        break
    else:
        print("Некоректне значення. Введіть число!")