def is_prime(number):
    if number < 2:
        return False
    for i in range(2,number):
        if number % i == 0:
            return False
    return True

def f(n):
    count = 0
    candidate = 1
    while count < n:
        candidate += 1
        if is_prime(candidate):
            count += 1
    return candidate
if __name__ == "__main__":
    print(f(1))
    print(f(5))