"""Inheritance allows one class to acquire the attributes and methods of another class.
It helps us reuse existing code instead of writing the same code again."""

class Factorylahore(): # parent class / super class
    a = "I am an attribute mentioned inside factory"
    def hello(self):
       
       print("hello i am method mentioned inside factory")

class Factorykarachi(Factorylahore):
  pass

obj = Factorykarachi()   
obj2 = Factorylahore()
obj2.hello()



class Animal:
   def __init__(self,name):
      self.name = name

   def show(self):
      print(f"hello your name is {self.name}")  

class Human(Animal): 
    pass

animal1 = Animal("lion")
person1 = Human("ali")    

person1.show()


# super function works

class Animal:
   def __init__(self,name):
      self.name = name
  
   def show(self):
      print(f"hello your name is {self.name}")  

class Human(Animal): 
    def __init__(self, name,age):
       super().__init__(name)
       self.age = age


    def show(self):
         print(f"hello your name is {self.name} and age is {self.age}")    

animal1 = Animal("lion")
person1 = Human("ali",21)    

person1.show()
animal1.show()



class Animal:
    def __init__(self):
       pass

class Human:
   def __init__(self,name,age):
      pass

class Robots(Human,Animal) :
   name = "charli123"    

obj = Robots()

# print(obj.name)


# Example 1:
class Factory:
   def __init__(self,material,zips):
      self.material = material
      self.zips = zips

class BhopalFactory(Factory):
   def __init__(self,material,colour):
      super().__init__(material,zips)
      self.colour = colour


class PuneFactory(BhopalFactory(Factory)):
    def __init__(self,material,colour,pockets):
         super().__init__(material,zips)
         self.pockets = pockets
