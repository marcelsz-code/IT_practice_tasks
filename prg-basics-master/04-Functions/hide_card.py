def hide(card_number):
    number = 0
    for char in card_number:
        if char.isdigit():
            number += int(char)
        if number == 16:
            return card_number[:2] + "*" * 10 + card_number[-4:]