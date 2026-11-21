def remove_brackets(text):
    while "(" in text:
        left = text.rfind("(")
        right = text.find(")", left)

        if right != -1:
            part_to_remove = text[left : right + 1]
            text = text.replace(part_to_remove, "")
        else:
            break

    while "  " in text:
        text = text.replace("  ", " ")

    return text.strip()


source_text = "Падал (куда он там падал) прошлогодний (значит очень старый) снег (а почему не дождь) () (())."
result = remove_brackets(source_text)

print("Исходный текст:", source_text)
print("Укороченный текст:", result)