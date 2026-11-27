# tv_show.py file
# main program
from tv import TV


def main():
  # object creation
  my_tv = TV()

  # object usage
  my_tv.show_status()  # ii. Show TV status (off)
  my_tv.turn_on()  # iii. Turn TV on
  my_tv.show_status()  # iv. Show TV status (on)
  my_tv.turn_off()  # v. Turn TV off
  my_tv.show_status()  # vi. Show TV status (off)


if __name__ == "__main__":
  main()
