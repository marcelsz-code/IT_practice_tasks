class Phone:

  def __init__(self, brand, battery_level=50):
    self.brand = brand
    self.battery_level = battery_level
    self.is_on = False
    self.installed_apps = []

  def turn_on(self):
    self.is_on = True
    print(f"{self.brand} is now turned ON.")

  def charge(self, percent):
    self.battery_level = min(100, self.battery_level + percent) #wybiera mniejszą z dwóch liczb
    print(f"Charging... Battery level is now {self.battery_level}%.")

  def install_app(self, app_name):
    if self.is_on:
      self.installed_apps.append(app_name)
      print(f"Installed '{app_name}'.")
    else:
      print("Cannot install apps while the phone is turned OFF.")

  def display_info(self):
    status = "ON" if self.is_on else "OFF"
    print("\n--- SMARTPHONE PROPERTIES ---")
    print(f"Brand: {self.brand}")
    print(f"Status: {status}")
    print(f"Battery level: {self.battery_level}%")
    print(f"Installed apps: {', '.join(self.installed_apps) or 'None'}")
    print("-----------------------------\n")


def main():
  # Utworzenie obiektu smartfona
  my_phone = Phone("iPhone 15", battery_level=40)

  # Wywołanie metod (zachowań)
  my_phone.turn_on()
  my_phone.charge(35)
  my_phone.install_app("Spotify")
  my_phone.install_app("Maps")

  # Wyświetlenie właściwości obiektu
  my_phone.display_info()


if __name__ == "__main__":
  main()
