import random


class Thermometer:

  def __init__(self):
    self.is_on = False
    self.temperature = None

  def turn_on(self):
    self.is_on = True

  def turn_off(self):
    self.is_on = False

  def measure(self):
    if self.is_on:
      # Losowanie temperatury z zakresu 34.0 - 42.0 z dokładnością do 0.1 stopnia
      self.temperature = round(random.uniform(34.0, 42.0), 1) #losuje liczbę zmiennoprzecinkową z podanego przedziału, a round(..., 1) zaokrągla ją do jednego miejsca po przecinku
    else:
      print("Cannot measure temperature. The thermometer is turned off.")

  def display(self):
    if not self.is_on:
      print("Thermometer is turned off.")
      return

    if self.temperature is None:
      print("No measurement taken yet.")
      return

    if self.temperature >= 41.0:
      print(f"Temperature: {self.temperature}C (fever) CRITICAL TEMPERATURE!!")
    elif self.temperature >= 37.0:
      print(f"Temperature: {self.temperature}C (fever)")
    else:
      print(f"Temperature: {self.temperature}C")
