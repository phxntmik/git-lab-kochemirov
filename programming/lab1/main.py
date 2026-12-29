cities = {
    "Москва": 13100000,
    "Санкт-Петербург": 5600000,
    "Екатеринбург": 1540000,
    "Казань": 1310000,
    "Нижний Новгород": 1210000,
    "Чебоксары": 508000,
    "Канаш": 45000
}


def find_city(name, data):
    """Ищет население города без учёта регистра и пробелов."""
    clean_name = name.strip().title()
    if clean_name in data:
        return data[clean_name]
    return None


def invert_cities(data):
    """Строит словарь: население -> список городов."""
    result = {}
    for city, pop in data.items():
        result[pop] = result.get(pop, []) + [city]
    return result


def main():
    print(list(cities.keys()))
    for city in cities:
        print(city, cities[city])

    name = input("Введите название города: ")
    population = find_city(name, cities)
    if population is not None:
        print("Население:", population)
    else:
        print("Города нет")

    print(invert_cities(cities))


if __name__ == "__main__":
    main()