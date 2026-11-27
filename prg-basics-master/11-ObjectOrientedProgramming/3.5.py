from tv import TV


def main():
  my_tv = TV()
  my_tv.turn_on()

  # Ustawienie 7 kanałów
  channels = [
      "TVP1",
      "TVP2",
      "Polsat",
      "TVN",
      "Filmbox",
      "Discovery",
      "National Geographic",
  ]
  my_tv.set_channels(channels)

  # Zmiana kanałów i sprawdzanie statusu
  my_tv.show_status()  # TV is on, channel 1 (TVP1)
  my_tv.set_channel(4)
  my_tv.show_status()  # TV is on, channel 4 (TVN)
  my_tv.set_channel(7)
  my_tv.show_status()  # TV is on, channel 7 (National Geographic)
  my_tv.set_channel(10)  # Kanał spoza listy 7 stacji
  my_tv.show_status()  # TV is on, channel 10


if __name__ == "__main__":
  main()
