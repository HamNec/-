# 15.1. Кубы: число, возведенное в третью степень, называется «кубом». Нанесите на диа-
# грамму первые пять кубов, а затем первые 5000 кубов.
# import matplotlib.pyplot as plt

# x_values_5 = [1, 2, 3, 4, 5]
# y_values_5 = [x**3 for x in x_values_5]

# fig, ax = plt.subplots()
# ax.scatter(x_values_5, y_values_5, s=100) # S - размер точек

# ax.set_title("Числа от 1 до 5 в третьей степени", fontsize=24)
# ax.set_xlabel("Значение", fontsize=14)
# ax.set_ylabel("3-я степень значения", fontsize=14)

# ax.tick_params(axis='both', which='major', labelsize=14)

# plt.show()

# x_values_5000 = list(range(1, 5001))
# y_values_5000 = [x**3 for x in x_values_5000]

# fig, ax = plt.subplots()
# ax.scatter(x_values_5000, y_values_5000, s=10)

# ax.set_title("Числа от 1 до 5000 в кубе", fontsize=24)
# ax.set_xlabel("Значение", fontsize=14)
# ax.set_ylabel("Куб значения", fontsize=14)
# ax.tick_params(axis='both', which='major', labelsize=14)

# ax.axis([0, 5500, 0, 130000000000])

# plt.show()

# 15.2. Цветные кубы: примените цветовую карту к диаграмме с кубами.
# import matplotlib.pyplot as plt

# x_values = list(range(1, 5001))
# y_values = [x**3 for x in x_values]

# plt.style.use('seaborn-v0_8')
# fig, ax = plt.subplots()

# ax.scatter(x_values, y_values, c=y_values, cmap=plt.cm.Blues, s=10)

# ax.set_title("Цветные кубы", fontsize=24)
# ax.set_xlabel("Значение", fontsize=14)
# ax.set_ylabel("Куб значения", fontsize=14)
# ax.tick_params(axis='both', which='major', labelsize=14)

# ax.axis([0, 5500, 0, 130000000000])

# plt.show()

# # 15.3. Молекулярное движение: измените программу rw_visual.py и замените plt.scatter()
# # вызовом plt.plot(). Чтобы смоделировать путь пыльцевого зерна на поверхности водя-
# # ной капли, передайте значения rw.x_values и rw.y_values и включите аргумент linewidth. 
# # Используйте 5000 точек вместо 50 000.
import matplotlib.pyplot as plt
from random import choice

class RandomWalk:

    def __init__(self, num_points=5000):
        self.num_points = num_points
        self.x_values = [0]
        self.y_values = [0]

    def fill_walk(self):
        while len(self.x_values) < self.num_points:

            x_step = choice([1, -1]) * choice([0, 1, 2, 3, 4])
            y_step = choice([1, -1]) * choice([0, 1, 2, 3, 4])

            if x_step == 0 and y_step == 0:
                continue

            self.x_values.append(self.x_values[-1] + x_step)
            self.y_values.append(self.y_values[-1] + y_step)

rw = RandomWalk(5000)
rw.fill_walk()

fig, ax = plt.subplots()
ax.plot(rw.x_values, rw.y_values, linewidth=2)
ax.set_title("Молекулярное движение")
plt.show()