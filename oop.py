""" Assignment 1: Design Your Own Class! 🏗️
Create a class representing anything you like (a Smartphone, Book, or even a Superhero!).
Add attributes and methods to bring the class to life!
Use constructors to initialize each object with unique values.
Add an inheritance layer to explore polymorphism or encapsulation.
Activity 2: Polymorphism Challenge! 🎭

Create a program that includes animals or vehicles with the same action (like move()). However, make each class define move() differently (for example, Car.move() prints "Driving" 🚗, while Plane.move() prints "Flying" ✈️)."""


class Phone:
    def __init__(self, color, model):
        self.color = color
        self.model = model
class Bottle:
    def __init__(self, color):
        self.color = color

my_phone = Phone("black","A13")
sister_phone = Phone("pink", "A55")

my_bottle = Bottle("blue")

for item in [my_bottle, my_phone, sister_phone]:
    print(item.color())

print(my_phone.color)
print(sister_phone.model)

