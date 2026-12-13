#Предложите пользователю ввести два числа. Если первое число больше второго, сначала выведите второе число, а потом первое. 
# В противном случае выведите сначала первое число, а потом второе.
first_number = int(input("Введите первое число: "))
second_number = int(input("Введите второе число: "))
if (first_number > second_number):
    print (second_number, first_number)
else:
    print (first_number, second_number)

#Предложите пользователю ввести любимый цвет. Если он введет «red», «RED» или «Red», выведите сообщение «I like red too». 
# В противном случае выведите сообщение «I don’t like [colour], I prefer red».
colour = input('Введите любимый цвет: ')
if colour == "red" or colour == "RED" or colour == "Red":
    print ('I like red too')
else:
    print (f"I don't like {colour}, I prefer red")