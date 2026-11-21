def factorial(n):
    # Warunek bazowy : 0! = 1 oraz 1! = 1
    if n == 0 or n == 1:
        return 1

    # Krok rekurencyjny: n! = n * (n - 1)!
    if n > 1:
        return n * factorial(n - 1)

if __name__ == "__main__":
    n = 5
    print(f"{n}! = {factorial(n)}")


#def factorial_iterative(n):
    #result = 1
    #for i in range(1, n + 1):
        #result *= i
    #return result
