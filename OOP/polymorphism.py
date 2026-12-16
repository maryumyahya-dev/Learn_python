 # Method Override work with inheritance 

class Animal:
    def show(self):
        print("hello i am ali")

class Human(Animal):
    def show(self):
        print("how are you")

obj = Human()
obj.show()



#  multiple clases multiple method,name same but seprately clases se define hty

class Animal:
    def show(self):
        print("i am showing")

class Human:
    def show(self):
        print("hello i am also showing")

obj = Animal()

obj2 = Human() 

obj.show()
obj2.show()
