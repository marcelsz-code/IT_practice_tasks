# tv_show.py file
from tv import TV


def main():
  my_tv = TV()

  my_tv.show_status()  # Telewizor wyłączony -> "TV is off"
  my_tv.turn_on()  # Włączenie telewizora
  my_tv.show_status()  # Telewizor włączony -> "TV is on, channel 1"
  my_tv.turn_off()  # Wyłączenie telewizora
  my_tv.show_status()  # Telewizor wyłączony -> "TV is off"


if __name__ == "__main__":
  main()
