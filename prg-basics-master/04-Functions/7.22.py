def f(name):
    acronym = ""
    for word in name.split(): #dzieli tekst w miejscach występowania spacji na listę osobnych słów
        acronym += word[0]
    return acronym

if __name__ == "__main__":
    print(f("Internet of Things"))
    print(f("For Your Information"))
    print(f("Python"))
