#Without the __init__() method, you would need to set properties manually for each object:
class Person:
    pass
p1 = Person()
p1.name = "Urooj"
p1.age = 21
print(p1.name)
print(p1.age)
#With __init__(), you can set initial values when creating the object:
class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
p1 = Person("Amna",21)
print(p1.name)
print(p1.age)#Toh values bahar se Person("Amna", 21) mein deni hoti hain — andar hardcode nahi karni.
#Agar andar hardcode karna hi ho toh
class Person:
    def __init__(self):        # koi parameter nahi
        self.name = "Amna"    # seedha andar likh do
        self.age = 21

p1 = Person()   # ✅ Works! Koi argument nahi chahiye
print(p1.name)  # Amna
print(p1.age)   # 21
#You can also set default values for parameters in the __init__() method:
class Person:
    def __init__(self,name,age =18):
        self.name = name
        self.age = age
p1 = Person("Emil")
p2 = Person("tobias",21)
print(p1.name,p1.age)
print(p2.name,p2.age)
#Multiple Parameters
class person:
    def __init__(self,name,age,city,country):
        self.name = name
        self.age = age
        self.city = city
        self.country = country
p1 = person("urooj",21,"Wah","Pak")
print(p1.name)
print(p2.age)
print(p1.city)
print(p1.country)
#Code challenge
class Dog():
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def bark(self):
        print(self.name + " says Woof!")
d1 = Dog("Buddy",3)
d1.bark()
