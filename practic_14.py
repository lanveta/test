"""Задание 1. Создайте класс Rectangle с атрибутами width и height.
Добавьте методы для вычисления площади и периметра. Запросите у
пользователя значения сторон, создайте объект и выведите площадь и
периметр."""

class Rectangle:

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def square(self):
        return(self.width*self.height)
    
    def perimeter(self):
        return(2*(self.width+self.height))

if __name__ == "__main__":

    width = float(input("Введите высоту: "))
    height = float(input("Введите ширину: "))

    result = Rectangle(width, height)

    print(f"Площадь: {result.square}")
    print(f"Периметр: {result.perimeter}")


"""Задание 2. Создайте класс BankAccount с атрибутами owner и balance (по
умолчанию 0). Реализуйте методы deposit(amount) и withdraw(amount). При
снятии проверяйте, достаточно ли средств. Запросите у пользователя имя
владельца, начальный баланс (опционально), затем в цикле позволяйте
вносить или снимать деньги до команды "exit". Выводите баланс после каждой
операции."""