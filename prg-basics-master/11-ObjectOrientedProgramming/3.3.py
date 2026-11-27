# tv_show.py file
from tv import TV


def main():
  my_tv = TV()  # i. Create a TV set
  my_tv.show_status()  # ii. Show TV status
  my_tv.turn_on()  # iii. Turn TV on
  my_tv.show_status()  # iv. Show TV status
  my_tv.set_channel(5)  # v. Change TV channel to 5
  my_tv.show_status()  # vi. Show TV status
  my_tv.turn_off()  # vii. Turn TV off
  my_tv.show_status()  # viii. Show TV status


if __name__ == "__main__":
  main()
