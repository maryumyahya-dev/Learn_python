# simplify complexed 
"""Abstraction hides unnecessary internal implementation details and shows
   only essential features to the user."""

from abc import ABC , abstractmethod

class abstract(ABC):
    @abstractmethod
    def perimeter(self):
         pass

    @abstractmethod
    def area(self):
        pass

    
class square :
    def __init__(self,side) :
        self.side = side

    def area(self):
            print("i have created this")


class circle:
    def __init__(self,radius):
        self.radius = radius

    def perimeter(self):
        print("i have created")

    def area(self):
        print("i have created this")

obj = circle(7) 
obj2 = square(12)           



from abc import ABC, abstractmethod

class ATM(ABC):

    @abstractmethod
    def withdraw(self):
        pass


class MyATM(ATM):

    def withdraw(self):
        print("Money withdrawn successfully")


atm = MyATM()
atm.withdraw()