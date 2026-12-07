#oops concepts - uses resuing of codes, easy to maning, optimization
#class-a blueprint for creating objects
#object - real world entity which have state and behaviour

# Class	Objects
# Fruit	Apple, Banana, Mango
# Car	Volvo, Audi, Toyota

class myclass:
    x=5
p1=myclass()
print(p1.x)

#__init__() method is used to assign values to object propertie

class person:
    def __init__(self,name,email):
        self.name=name
        self.email=email

    def greet(self):
        print("hello my name is "+self.name)
p1=person("fwefqew","erfergrgragr")


class person:
    def __init__(self,name,email="dfqfqwffefe"):
        self.name=name
        self.email=email
p1=person("fwefqew")

print(p1.name)
print(p1.email)

#self parameter- it the currrent instance of the class 


class person:
    king=""
    def __init__(self,name,email):
        self.name=name
        self.email=email

    def greet(self):
        return "hello my name is " + self.name
    def welcome(self):
        message=self.greet()
        print(message + ", welcome to my web")
p1=person("fwefqew","erfergrgragr")
p1.welcome()

#modifing class properties

p1.name="rfqergqerfer"
print(p1.name)

p1.king="lion"
print(p1.king)

# del p1.email
# print(p1.email)

# adding new prperties 

p1.gender="gojja"
p1.sex="bisexual"

print(p1.gender)
print(p1.sex)


#calculator

class calculator:
    def add(self,a,b):
        return a+b
    def mult(self,a,b):
        return a*b
p1=calculator()
print(p1.add(1,3))
print(p1.mult(9,9))

#inheritance - inherits all the methods and properties from another class.
#super is used to aquire all methods and properties from the parent calss
class Person:
  def __init__(self, fname, lname):
    self.firstname = fname
    self.lastname = lname

  def printname(self):
    print(self.firstname, self.lastname)

class Student(Person):
  def __init__(self, fname, lname,year):
    super().__init__(fname, lname)
    self.year=year

  def welcome(self):
    print("Hello", self.firstname)

x = Student("Mike", "Olsen",2019)
x.printname()
print(x.year)
x.welcome()

#Different classes with the same method:

class Car:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Drive!")

class Boat:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Sail!")

class Plane:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Fly!")

car1 = Car("Ford", "Mustang")       #Create a Car object
boat1 = Boat("Ibiza", "Touring 20") #Create a Boat object
plane1 = Plane("Boeing", "747")     #Create a Plane object

for x in (car1, boat1, plane1):
  x.move()

#encaupsulation:hiding internal process showing propety 

class Person:
  def __init__(self, name, age):
    self.name = name
    self.__age = age

  def get_age(self):
    return self.__age

p1 = Person("Tobias", 25)
print(p1.get_age())

#accessing inner using out class

class Outer:
  def __init__(self):
    self.name = "Outer"

  class Inner:
    def __init__(self):
      self.name = "Inner"

    def display(self):
      print("Hello from inner class")

outer = Outer()
inner = outer.Inner()
inner.display()

#multiple inner classes

class Computer:
  def __init__(self):
    self.cpu = self.CPU()
    self.ram = self.RAM()

  class CPU:
    def process(self):
      print("Processing data...")

  class RAM:
    def store(self):
      print("Storing data...")

computer = Computer()
computer.cpu.process()
computer.ram.store()