class C:

  def __init__(self, points):
    self.points = points

  def m(self, n):
    count = 0
    for x, y in self.points:
      if x > 0 and y > 0:
        count += 1
    return count >= n


def main():
  plane = C([[2, 3], [1, 8], [-6, 4], [3, -7]])
  print(plane.m(2))  # True
  print(plane.m(3))  # False


if __name__ == "__main__":
  main()
