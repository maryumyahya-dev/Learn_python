"""OOP stands for Object-Oriented Programming.
It is a programming approach in which we organize our code using Classes and Objects.
OOP helps us write reusable, organized, and easy-to-maintain code."""

class Factory:
    a = 12 # attribute

    def hello(self): # method 
        print("how are you")
    print("hello how are you i m getting initalized ")     

print(Factory().a)   
Factory().hello()   



class Factory:
    a = 12 # attribute

    def hello(self): # method 
        print("how are you")
    # print("hello how are you i m getting initalized ")  

obj = Factory()  # varibale become object instance of class
print(obj.a)


class Animals:

    name = "lion" # class attribute 

    # instance mean object 

    def __init__(self,age):
        self.age = age # instance attribute

    def show(self): # instance method
        print("how are you and your age is {self.age}")


    @classmethod # decorator target class location
    def hello(cls):   
        print("how are you girl")

# self : target object location
# cls : target class location

    @staticmethod
    def static():
        print("how are you")

obj = Animals(12)
obj.show()
obj.hello() # call static method
