def sum_natural(n):
    if n == 1:
        return 1
    return n + sum_natural(n - 1)

if __name__ == "__main__":
    result = sum_natural(10)
    print(f"Suma liczb z przedziału <1, 10> wynosi: {result}")  # 55
