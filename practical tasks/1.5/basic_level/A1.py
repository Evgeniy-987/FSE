def remove_brackets(text):
    # Пока в строке есть хотя бы одна открывающая скобка
    while "(" in text:
        # Ищем самую последнюю открывающую скобку (rfind)
        left = text.rfind("(")
        # Ищем закрывающую скобку после найденной открывающей
        right = text.find(")", left)

        # Если закрывающая скобка найдена — вырезаем фрагмент вместе со скобками
        if right != -1:
            part_to_remove = text[left : right + 1]
            text = text.replace(part_to_remove, "")
        else:
            # Если закрывающей скобки нет, прерываем цикл во избежание зависания
            break

    # Убираем двойные пробелы, которые могли остаться после удаления скобок
    while "  " in text:
        text = text.replace("  ", " ")

    return text.strip()


# Пример работы программы
source_text = "Падал (куда он там падал) прошлогодний (значит очень старый) снег (а почему не дождь) () (())."
result = remove_brackets(source_text)

print("Исходный текст:", source_text)
print("Укороченный текст:", result)