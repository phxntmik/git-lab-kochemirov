cities = {
    "Москва": 13100000,
    "Санкт-Петербург": 5600000,
    "Екатеринбург": 1540000,
    "Казань": 1310000,
    "Нижний Новгород": 1210000,
    "Чебоксары": 508000,
    "Канаш": 45000
}

print(list(cities.keys()))
for city in cities:
    print(city, cities[city])

s = input("Введите название города: ").strip().title()
if s in cities:
    print("Население:", cities[s])
else:
    print("Города нет")

new = {}
for city in cities:
    k = cities[city]
    new[k] = new.get(k, []) + [city]

print(new)