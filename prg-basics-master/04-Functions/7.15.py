def f(detector):
    people_in_room = 0
    for event in detector:
        if event == "+":
            people_in_room += 1
            if people_in_room >= 3:
                return True
        elif event == "-":
            people_in_room -= 1
    return False

if __name__ == "__main__":
    print(f("+-+++-+---"))
    print(f("+-+-+-+-"))
    print(f("+-++-+--"))
    print(f("+-++-++-+---"))
