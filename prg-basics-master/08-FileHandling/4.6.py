file_name = input('File name: ')

try:
    with open(file_name, 'r', encoding='utf-8') as file:
        content = file.read()

    lines = content.splitlines()
    words = content.split()

    print('Number of lines:', len(lines))
    print('Number of characters:', len(content))
    print('Number of words:', len(words))

except FileNotFoundError:
    print(f"Error: The file '{file_name}' does not exist.")
