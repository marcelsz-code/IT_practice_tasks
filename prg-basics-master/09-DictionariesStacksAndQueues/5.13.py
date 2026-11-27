stack = []

while True:
  token = input('Enter a number, operator (+ - * /), or =: ').strip()

  # iii. Znak równości – zdejmujemy ostateczny wynik ze stosu i kończymy
  if token == '=':
    result = stack.pop()
    print('Result:', result)
    break

  # ii. Operator – zdejmujemy dwie liczby ze stosu, wykonujemy działanie i wynik odkładamy na stos
  elif token in ('+', '-', '*', '/'):
    b = stack.pop()  # Druga liczba (na szczycie stosu)
    a = stack.pop()  # Pierwsza liczba (poniżej)

    if token == '+':
      stack.append(a + b)
    elif token == '-':
      stack.append(a - b)
    elif token == '*':
      stack.append(a * b)
    elif token == '/':
      stack.append(a / b)

  # i. Liczba – wrzucamy ją na stos
  else:
    stack.append(float(token))
