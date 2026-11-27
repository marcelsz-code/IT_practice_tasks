from tv import TV


def main():
  my_tv = TV()
  my_tv.turn_on()
  my_tv.set_channels(["TVP1", "TVP2", "Polsat", "TVN"])

  my_tv.show_status()  # volume 0

  # Zwiększanie głośności
  my_tv.volume_up()
  my_tv.volume_up()
  my_tv.volume_up()
  my_tv.show_status()  # volume 3

  # Zmniejszanie głośności
  my_tv.volume_down()
  my_tv.show_status()  # volume 2

  # Próba przekroczenia maksymalnej głośności (10)
  for _ in range(15):
    my_tv.volume_up()
  my_tv.show_status()  # volume 10 (zatrzymuje się na 10)

  # Próba zejścia poniżej minimalnej głośności (0)
  for _ in range(15):
    my_tv.volume_down()
  my_tv.show_status()  # volume 0 (zatrzymuje się na 0)


if __name__ == "__main__":
  main()
