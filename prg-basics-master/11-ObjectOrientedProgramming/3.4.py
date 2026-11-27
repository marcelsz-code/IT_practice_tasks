# tv_show.py file
from tv import TV


def main():
  my_tv = TV()  # i. Create a TV set
  my_tv.show_status()  # ii. Show TV status
  my_tv.turn_on()  # iii. Turn TV on
  my_tv.show_status()  # iv. Show TV status
  my_tv.show_channels()  # v. Display the list of available channels (empty)

  # vi. Set TV channels: TVP1, TVP2, Polsat, TVN, Filmbox, Discovery
  channels = ["TVP1", "TVP2", "Polsat", "TVN", "Filmbox", "Discovery"]
  my_tv.set_channels(channels)

  my_tv.show_channels()  # vii. Display the list of available channels
  my_tv.show_status()  # viii. Show TV status
  my_tv.turn_off()  # ix. Turn TV off


if __name__ == "__main__":
  main()
