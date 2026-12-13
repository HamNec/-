# Создайте класс Book с атрибутами title, author и year. Добавьте метод get_age(), 
# который возвращает количество лет с момента публикации книги. Создайте несколько экземпляров класса и выведите информацию о них.
class Book():
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
    def get_age(self):
        current_year = 2026
        return current_year - self.year
book1 = Book("Les Misérables", "Victor Huho", 1862)
book2 = Book("Great Expectations", "Charles Dickens", 1860)
book3 = Book("Das Parfum. Die Geschichte eines Mörders", "Patrick Süskind", 1985)

print(f"Book Title: {book1.title}")
print(f"Author: {book1.author}")
print(f"Year of edition: {book1.year}")
print(f"Book's age: {book1.get_age()}")
print()

print(f"Book Title: {book2.title}")
print(f"Author: {book2.author}")
print(f"Year of edition: {book2.year}")
print(f"Book's age: {book2.get_age()}")
print()

print(f"Book Title: {book3.title}")
print(f"Author: {book3.author}")
print(f"Year of edition: {book3.year}")
print(f"Book's age: {book3.get_age()}")


# Ресторан: создайте класс с именем Restaurant. Метод __init__() класса Restaurant должен содержать два атрибута: 
# restaurant_name и cuisine_type. Создайте метод describe_ restaurant(), который выводит два атрибута, и метод open_restaurant(), 
# который выводит сообщение о том, что ресторан открыт
class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"Restaurant name is {self.restaurant_name}")
        print(f"Cuisine type is {self.cuisine_type}")

    def open_restaurant(self):
        print(f"{self.restaurant_name} is open")

# Создайте класс Shape с методом area(). Затем создайте классы Rectangle и Circle, которые наследуются от Shape и 
# реализуют метод area() для расчета площади прямоугольника и круга соответственно. Создайте несколько объектов каждого класса 
# и выведите их площади.
class Shape:
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, length):
        self.width = width
        self.length = length
    def area(self):
        return self.width * self.length

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14 * self.radius ** 2

Rectangle1 = Rectangle(1, 2)
Rectangle2 = Rectangle(3, 4)
Circle1 = Circle(5)
Circle2 = Circle(6)

print(f"The first Rectangle's area is: {Rectangle1.area()}")
print(f"The second Rectangle's area is: {Rectangle2.area()}")
print(f"The first circle's area is: {Circle1.area()}")
print(f"The second circle's area is: {Circle2.area()}")