# public Attributes and methods 
class Factory:
    a = "lahore"

    def show(self):
      print("hello i am here")

class Karachi(Factory) :
   def show2(self):
      print(super().a)

obj = Karachi()
obj.show2()          

# access modifiers /private data 

class Demo:
   def __init__show(self):
      self.name = "public member"
      self._age = 21
      self.__salary = 50000


   def show(self):
      print("inside the class:")
      print("public:", self.name)
      print("protected", self._age)
      print("private:", self.__salary)


obj = Demo()
obj.show()