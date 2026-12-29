points = {
    'A': 1, 'E': 1, 'I': 1, 'L': 1, 'N': 1, 'O': 1, 'R': 1, 'S': 1, 'T': 1, 'U': 1,
    'D': 2, 'G': 2,
    'B': 3, 'C': 3, 'M': 3, 'P': 3,
    'F': 4, 'H': 4, 'V': 4, 'W': 4, 'Y': 4,
    'K': 5,
    'J': 8, 'X': 8,
    'Q': 10, 'Z': 10
}

def calculate_score(word, table):
    total = 0
    for letter in word:
        total += table.get(letter, 0)
    return total

def main():
    try:
        with open("word.txt", "r", encoding="utf-8") as f:
            word = f.read().strip().upper()
    except FileNotFoundError:
        print("Ошибка: файл не найден")
        return
    if not word:
        print("Ошибка: файл со словом пуст")
        return
    score = calculate_score(word, points)
    print(f"Слово: {word}, очки: {score}")

if __name__ == "__main__":
    main()