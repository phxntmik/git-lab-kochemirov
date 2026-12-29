a = []
try:
    with open("lb15.txt", 'r', encoding='utf-8') as file:
        for s in file:
            if s.strip() == "":
                continue
            try:
                r = [int(x) for x in s.split()]
            except ValueError:
                print("Ошибка: в строке не числа")
                exit()
            a.append(r)
except FileNotFoundError:
    print("Ошибка: файл lb15.txt не найден")
    exit()

for i in range(len(a)):
    for j in range(len(a[i])):
        if a[i][j] > 0:
            a[i][j] = -a[i][j]
        elif a[i][j] < 0:
            a[i][j] = 0

try:
    with open("lb15_result.txt", 'w', encoding='utf-8') as file:
        for r in a:
            s = ' '.join(str(n) for n in r)
            file.write(s + '\n')
except Exception as err:
    print("Ошибка записи в файл")

try:
    with open("lb15_result.txt", 'r', encoding='utf-8') as file:
        for r in file:
            print(r.strip())
except Exception as err:
    print("Ошибка чтения результата")