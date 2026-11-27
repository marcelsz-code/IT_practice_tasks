from thermometer import Thermometer


def main():
  # i. Create a thermometer
  thermometer = Thermometer()

  # ii. Turn thermometer on
  thermometer.turn_on()

  # iii. Measure temperature
  thermometer.measure()

  # iv. Display temperature
  thermometer.display()

  # v. Turn thermometer off
  thermometer.turn_off()


if __name__ == "__main__":
  main()
