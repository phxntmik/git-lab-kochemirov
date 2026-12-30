def matr(f):
    a = []
    with open(f, 'r', encoding='utf-8') as file:
        for s in file:
            if s.strip() == "":
                continue
            try:
                row = [int(x) for x in s.split()]
            except ValueError:
                print("Ошибка: в строке не числа")
                return None
            a.append(row)
    return a

def new_matr(a):
    for i in range(len(a)):
        for j in range(len(a[i])):
            if a[i][j] > 0:
                a[i][j] = -a[i][j]
            elif a[i][j] < 0:
                a[i][j] = 0
    return a

def write_matrix(f, a):
    with open(f, 'w', encoding='utf-8') as file:
        for row in a:
            file.write(' '.join(str(n) for n in row) + '\n')

def main():
    try:
        a = matr("lb15.txt")
    except FileNotFoundError:
        print("Ошибка: файл lb15.txt не найден")
        return
    if a is None:
        return
    print("Исходная матрица:")
    for row in a:
        print(row)
    new = new_matr(a)
    write_matrix("lb15_result.txt", new)
    print("Результат:")
    for row in new:
        print(row)

if __name__ == "__main__":
    main()