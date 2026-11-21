def f(text):
    if len(text) <= 1:
        return text
    result = text[0]
    for char in text[1:]:
        result += "-" + char
    return result

if __name__ == "__main__":
    print(f("University"))
    print(f("UE"))
    print(f("x"))
    print(f(""))