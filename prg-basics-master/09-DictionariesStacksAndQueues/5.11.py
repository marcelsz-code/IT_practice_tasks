import json
import os #wbudowany moduł, który pozwala programowi komunikować się z systemem operacyjnym (Windows, macOS, Linux) i zarządzać plikami oraz folderami.

filename = 'voting.json'

# Read the contents of the json file
if os.path.exists(filename): #sprawdza, czy plik voting.json fizycznie istnieje już na dysku. Bez tego przy pierwszym uruchomieniu programu zakończyłby się błędem
  with open(filename, mode='r', encoding='utf-8') as file:
    votes = json.load(file)
else:
  votes = {}

# Vote for a person
person_name = input('Name of the person you are voting for: ').strip()

if person_name in votes:
  votes[person_name] += 1
else:
  votes[person_name] = 1

# Save voting data to json file
with open(filename, mode='w', encoding='utf-8') as file:
  json.dump(votes, file, indent=4, ensure_ascii=False)
