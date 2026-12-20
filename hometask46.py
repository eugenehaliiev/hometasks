while True:
    user_input = input("Введіть строку: ")
    words = user_input.split()
    if words:
        break
    print("Порожній рядок, спробуйте ще раз!")
words.reverse()
words[0] = words[0].capitalize()
words[-1] = words[-1].lower()
result = " ".join(words)
print(f'Перевернута строка: {result}')
