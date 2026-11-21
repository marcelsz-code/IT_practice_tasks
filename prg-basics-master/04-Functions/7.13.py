def f(n):
    result = ""
    for i in range(1, n + 1):
        result += str(i)
    return result
if __name__ == '__main__':
    print(f(11))
    print(f(5))