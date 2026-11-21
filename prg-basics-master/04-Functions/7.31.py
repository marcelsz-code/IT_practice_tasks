def power(x, n):
    if n == 0:
        return 1
    return x * power(x, n - 1)

if __name__ == "__main__":
    result = power(5, 3)
    print(f"5^3 = {result}")
