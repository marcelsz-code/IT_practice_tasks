def f(n):
    if n <= 0:
        return ""
    result = "*"
    for _ in range(n - 1):
        result += "/*"
    return result

if __name__ == '__main__':
    print (f(5))
    print (f(1))