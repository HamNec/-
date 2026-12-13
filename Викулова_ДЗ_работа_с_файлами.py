# 1. Создайте новый файл с именем Numbers.txt. Добавьте в него пять чисел, которые хранятся в одной строке и разделяются только запятыми. 
# После запуска программы найдите папку, в которой располагается ваша программа; убедитесь в том, что файл был создан. 
# В системе Windows для просмотра содержимого нового текстового файла проще всего воспользоваться «Блокнотом».
filenumbers = open('Numbers.txt', 'w')
filenumbers.write('5,10,15,20,25')

# 2. Создайте и заполните .csv файл, где есть три столбца: Книги, Автор, год выпуска. Назовите его Books.csv.
line1 = "Книги,Автор,Год выпуска\n"
line2 = "Парфюмер,Патрик Зюскинд,1985\n"
line3 = "Дубровский,А.С.Пушкин,1841\n"
line4 = "Голубое сало,Владимир Сорокин,1999\n"

filebooks = open('Books.csv', 'w')
filebooks.write(line1)
filebooks.write(line2)
filebooks.write(line3)
filebooks.write(line4)

# 3. Используя файл Books.csv из предыдущей программы, предложите пользователю ввести новую запись и добавьте ее в конец файла. 
# Выведите каждую строку файла .csv в отдельной строке.#
print('Введите данные о новой книге: ')
book = input('Название книги: ')
author = input('Автор: ')
year = input('Год выпуска: ')

filebooks = open('Books.csv', 'a')
filebooks.write(f'{book},{author},{year}\n')

filebooks.close

filebooks = open('Books.csv', 'r')
for row in filebooks:
    print(row)

filebooks.close