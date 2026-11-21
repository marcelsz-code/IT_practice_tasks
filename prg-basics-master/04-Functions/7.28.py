def f(dice):
    max_streak = 0
    current_streak = 0
    best_digit = ""
    prev_digit = ""

    for digit in dice:
        if digit == prev_digit:
            current_streak += 1
        else:
            current_streak = 1
            prev_digit = digit

        if current_streak > max_streak: #przechowują najdłuższą dotychczasową serię oraz odpowiadającą jej cyfrę
            max_streak = current_streak
            best_digit = digit

    return int(best_digit)

if __name__ == "__main__":
    print(f("5233165554211"))
    print(f("2133"))
