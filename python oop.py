#used in games, banking apps,Ecommerce,school system,
class myclass:
    x = 5
p1 = myclass()

print(p1.x)
#You can delete objects by using the del keyword:
#can create multiple objects from the same class:
class Students:
    x = 45
p1 = Students()
p2 = Students()
p3 = Students()
print(p1.x)
print(p2.x)
print(p3.x)
#class definitions cannot be empty, but if you for some reason have a class definition with no content, put in the pass statement to avoid getting an error.
class myclass:
    pass
#Code challenge
class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def greet(self):
        print("Hello,my name is" + self.name)
p1 = Person("John",36)
p1.greet()