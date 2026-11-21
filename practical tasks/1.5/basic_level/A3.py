text = input("Введите текст: ")

# Разбиваем строку на список слов по пробелам
words = text.split()

abbreviation = ""

for word in words:
    # Условие: длина слова должна быть не меньше 3
    if len(word) >= 3:
        # Берём первую букву и делаем её заглавной
        abbreviation += word[0].upper()

print("Вывод:", abbreviation)