# Создайте список с названиями двух видов спорта. Предложите пользователю ввести свой любимый вид спорта и добавьте его в конец списка. 
# Отсортируйте список и выведите его.
sports_list = ['football', 'hockey']
sport = input ('Write down your favourite sport: ')
sports_list.append(sport)
sports_list.sort()
print(sports_list)

# Создайте кортеж, содержащий информацию о трех различных городах. Каждый элемент кортежа должен содержать следующую информацию о городе: 
# название, количество жителей, площадь в км².Выведите информацию о каждом городе на экран, используя оператор `print()` и доступ к элементам 
# кортежа по индексам.
cities_tuple = ('Москва, 13274285 человек, 2561км2', 'Санкт-Петербург, 5652922 человек, 1439км2', 'Новосибирск, 1637266 человек, 503км2')
print('Город:', cities_tuple[0])
print('Город:', cities_tuple[1])
print('Город:', cities_tuple[2])

# Предложите пользователю ввести названия четырех любимых блюд и сохраните их в словаре с числовыми индексами, начиная с 1. 
# Выведите содержимое словаря с указанием индексов и элементов. Спросите пользователя, какой элемент он хочет исключить, и удалите его из списка. 
# Отсортируйте оставшиеся данные и выведите содержимое словаря.
dishes_dict = {}
first_dish = input('Write down the first favourite dish: ') 
dishes_dict[1] = first_dish
second_dish = input('Write down the second favourite dish: ')
dishes_dict[2] = second_dish
third_dish = input('Write down the third favourite dish: ')
dishes_dict[3] = third_dish
fourth_dish = input('Write down the fourth favourite dish: ')
dishes_dict[4] = fourth_dish
print('Вот список ваших любимых блюд:', dishes_dict)
delete = int(input('Введите номер блюда, которое вы хотите исключить: '))
del dishes_dict[delete]
sorted_values_list = sorted(dishes_dict.values())
sorted_dishes_dict = {}
for sort_value in sorted_values_list:
    for key, value in dishes_dict.items():
        if value == sort_value:
            sorted_dishes_dict[key] = sort_value
print(sorted_dishes_dict)