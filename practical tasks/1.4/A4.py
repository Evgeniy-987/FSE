def is_valid_card(card_number: str) -> bool:
    card_number = card_number.replace(" ", "").replace("-", "")

    if not card_number.isdigit() or not (13 <= len(card_number) <= 19):
        return False

    total_sum = 0
    reversed_digits = card_number[::-1]

    for index, char in enumerate(reversed_digits):
        digit = int(char)

        if index % 2 == 1:
            digit *= 2
            if digit > 9:
                digit -= 9

        total_sum += digit

    return total_sum % 10 == 0


def get_card_issuer(card_number: str) -> str:
    clean_number = card_number.replace(" ", "").replace("-", "")
    if clean_number.startswith("4"):
        return "Visa"
    elif clean_number.startswith(("51", "52", "53", "54", "55")):
        return "MasterCard"
    elif clean_number.startswith(("34", "37")):
        return "American Express"
    elif clean_number.startswith(("2200", "2201", "2202", "2203", "2204")):
        return "Белкарт / МИР"
    return "Неизвестная платежная система"


card = input("Введите номер кредитной карты: ")

if is_valid_card(card):
    issuer = get_card_issuer(card)
    print(f"Номер карты корректен! Платежная система: {issuer}")
else:
    print("Ошибка: неверный номер карты!")