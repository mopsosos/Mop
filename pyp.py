class Dog:
    def speak(self):
        print("Гав")


class Cat:
    def speak(self):
        print("Мяу")
        
animals = [Dog(), Cat()]

for animal in animals:
    animal.speak()
animals.speak()