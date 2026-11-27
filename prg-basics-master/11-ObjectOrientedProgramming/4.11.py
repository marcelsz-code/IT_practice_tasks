class C:

  def __init__(self, sectors):
    self.sectors = sectors #słownik zostaje zapisany jako atrybut reprezentujący sektory i liczbę kibiców

  def m1(self, s, n):
    self.sectors[s] = n #jeśli klucz s już istnieje (jak "G"), nadpisuje jego wartość na n, a jeśli go nie ma, dodaje nową parę klucz–wartość

  def m2(self, s):
    total = 0
    for sector in s:
      if sector in self.sectors: #sprawdza, czy dany sektor istnieje na stadionie
        total += self.sectors[sector]
    return total


def main():
  stadium = C({"A": 120, "D": 150, "G": 90, "K": 110})
  stadium.m1("G", 130)
  print(stadium.m2("GD"))  # 280 (130 + 150)
  print(stadium.m2("KEJ"))  # 110 (K=110; sektory E i J nie istnieją)


if __name__ == "__main__":
  main()
