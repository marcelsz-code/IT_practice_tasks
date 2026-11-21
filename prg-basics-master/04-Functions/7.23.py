def f(password):
    if len(password) < 6:
        return False
    for char in password:
        if password.count(char) > 1:
            return False
    return True

if __name__ == "__main__":
    print(f("ax15"))      # False
    print(f("book123"))   # False
    print(f("A2water3"))  # True
    print(f("qwerty"))    # True
    print(f(""))          # False
