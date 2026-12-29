points = {
    'A': 1, 'E': 1, 'I': 1, 'L': 1, 'N': 1, 'O': 1, 'R': 1, 'S': 1, 'T': 1, 'U': 1,
    'D': 2, 'G': 2,
    'B': 3, 'C': 3, 'M': 3, 'P': 3,
    'F': 4, 'H': 4, 'V': 4, 'W': 4, 'Y': 4,
    'K': 5,
    'J': 8, 'X': 8,
    'Q': 10, 'Z': 10
}

try:
    with open("word.txt", "r", encoding="utf-8") as f:
        word = f.read().strip().upper()
except FileNotFoundError:
    print("Ошибка: файл word.txt не найден")
    exit()

if not word:
    print("Ошибка: файл со словом пуст")
    exit()

sm = 0
for letter in word:
    sm += points.get(letter, 0)

print(f"Слово: {word}, очки: {sm}")