#POLYMORPHISM - Method Overriding
"""
class A:
    def show(self):
        print("this is  Parent class A")

class B(A):
    def show (self):
        print ("this is Child class")

obj = B()
obj.show()"""


class student:
    def __inint__(self):
        self.name = "tanishq"  #public attribute
        self._age = 24  #protected  attribute
        self.marks = 70 # private attribute (kabhi bhi class ke bahar direct access nahi ho sakta hai)
    
    def get_marks(self):#getter method
        print(self.__marks)


    def set_marks(Self,marks):#setter method
        self.__marks = marks
    
    def__secret(self):#private  method
        self.__secret()
obj = student()
obj.set_marks(55)
print(obj.name)
print(obj.age)
obj.get_marks()
obj.show()