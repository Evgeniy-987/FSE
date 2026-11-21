import re

text = input("Введите текст: ")

# Делим текст по пробелам, перед которыми стоят знаки . ! или ?
# \s+ обрабатывает один или несколько пробельных символов подряд
sentences = re.split(r"(?<=[.!?])\s+", text.strip())

print("\nВывод:")
count = 0
for sentence in sentences:
    sentence = sentence.strip()
    if sentence != "":
        print(sentence)
        count += 1

print(f"Предложений в тексте: {count}")