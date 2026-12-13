# Определите подпрограмму, которая предлагает пользователю ввести число и сохраняет его в переменной num. 
# Определите другую подпрограмму, которая использует значение num и проводит отсчет от 1 до этого числа.
def write_number():
    num = int(input('Введите число: '))
    return num
def count(num):
    for i in range(1, num + 1):
        print (i)
def main():
    num = write_number()
    count(num)
main()