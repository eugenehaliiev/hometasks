user_input = int(input("Введіть кількість пінгвінів: "))

penguin = [
    "    _~_    ",
    "   (o o)   ",
    "   / V \\   ",
    "  /( _ )\\  ",
    "   ^^ ^^   "
]
for line in penguin:
    print(line * user_input)