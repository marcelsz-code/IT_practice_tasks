speeds = [48, 47, 54, 50, 42, 68, 39, 46]

# Filter speeds higher than 50 km/h using an anonymous function
too_high = list(filter(lambda s: s > 50, speeds))

print(f"Recorded values: {','.join(map(str, speeds))}") #zamienia liczby na tekst i łączy je przecinkami bez spacji
print(f"Speed too high: {','.join(map(str, too_high))}")
