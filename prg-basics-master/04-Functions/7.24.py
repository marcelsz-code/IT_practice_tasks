def f(expression):
    result = int(expression[0])
    for i in range(1, len(expression), 2): # pętla przesuwa się co 2 znaki, dzięki czemu zmienna i zawsze wskazuje na indeks operatora, a i + 1 na stojącą zaraz za nim cyfrę.
        operator = expression[i]
        digit = int(expression[i + 1])
        if operator == "+":
            result += digit
        elif operator == "-":
            result -= digit
    return result

if __name__ == "__main__":
    print(f("2+3"))
    print(f("3+8+1"))
    print(f("2+3-4+5-0"))
