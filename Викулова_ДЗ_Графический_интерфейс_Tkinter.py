# 1. Создайте приложение "Счетчик кликов". Приложение должно содержать кнопку и метку, отображающую количество нажатий на кнопку. 
# При каждом нажатии на кнопку значение счетчика должно увеличиваться на 1.
from tkinter import *

def counter():
    global count
    count = count + 1
    label.config(text=str(count))

window = Tk()
window.title('Счётчик кликов') 
window.geometry('150x150')
count = 0

label = Label(window, text=str(count), font=('Times New Roman', 35))
button = Button(window, text='Кликай', command=counter)
label.pack(pady=20)
button.pack()

window.mainloop()

# 2. Создайте приложение "Конвертер температур". Приложение должно позволять пользователю вводить значение температуры в градусах Цельсия 
# и конвертировать его в градусы Фаренгейта. Результат конвертации должен отображаться на экране.

from tkinter import *

def conversion():
    c = float(celsius.get())
    farenheit = c * 9/5 + 32
    result.config(text=f'Результат: {farenheit}')

window = Tk()
window.title('Перевод из градусов Цельсия в Фаренгейт')
window.geometry('300x300')

celsius = Entry(window, font=('Times New Roman', 14))
celsius.pack(pady=5)

button = Button(window, text='Перевести в Фаренгейт', font=('Times New Roman', 12), command = conversion)
button.pack(pady=15)

result = Label(window, text='Результат: ', font=('Times New Roman', 14))
result.pack(pady=10)

window.mainloop()