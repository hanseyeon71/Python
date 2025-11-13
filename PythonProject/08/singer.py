class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def myfun(self):
        print("Hello my name is " + self.name)
        print("I'm %d years old." % self.age)


p1 = Person("John", 28)

p1.age = 29

print(p1.age)
p1.myfun()