"""INHERITANCE:
jab ke class dusri class ke sare attributed=s aur networks ko access kar paye 
1. Single Level -> ek parent class aur ek child class.
2. Mulitlevel -> 2 parent 
3. Hiearichal 
4. Multiple
5. Hybrid

child class / derived class -> jo properties(attributes/methods) ko inherit karti hai
parent class / base class -> jisme properties (attributes/ methods) hot hai
"""



# class Vehicle: #Parent class / base class
#     def __init__(self, name):
#         self.name = name

#     def show(self):
#         print(f"This is vehicle class show method",vehicle is {self.name})  

# class ElectricCar(vehicle):#child / derived class
#     def hello(self):
#         print("This is ElectricCar class...") {self.name}, {self.battery}


# obj = ElectrcCar("BMW,1200)
# obj.show()



# class vehicle:
#     def show(self):
#         print("this is vehicle class")


# class ElectricCar(vehicle):
#     def dusplay(self):
#         print("this is electricCar class")         


# class petrolcar(electriccar):
#     pass



# class vehicle:
#     def __init__(self.name):
#         self.name = name

#     def show(slef):
#         print(f"this is a vehicle class (self.name")







# class electricCar(vehicle):
#     def __init__(self.name battery):
#         super().__init__(name)
#         self.battery = battery   



"""

class vehicle: #parent class
    name = "vehicle"

    def show(self):
        print("this is vehicle class")

class electricCar(vehicle):#cgild class
    def display(self):
        'print("this is electricCar class")    


class petrolcar(vehicle):
    def greet(self):
        print("hello this is petrolcar class")


obj = petrollcar()
obj.show()
print(obj.name)
"""



# clas vehicle:
# def__init__(self,model,brand):
#     self.model = model 
#     self.brand = brand


# def start(self):
#     print(f"{self.model},{self.brand} starting..")

# class electriccar(vehicle):
#     def __init__(self,model,brand,battery):
#         super().__init__(model,brand)
#         self.battery = battery

#     def show(self):
#         print(f"{self.model},{self.brand},{self.battery} starting..")

# class petrolcar(vehicle):
#     def __init__(self,model,brand,ltr):
#         suoer().__init__(moedl,brand)
#         self.ltr = ltr

#     def run(self):
#         print(f"{self.model},{self.brand},{self.ltr} starting..")

# obj = petrolcar("MS" , "BMW" , 14)
# obj.run() 


class electricCar:
    def show(self):
        print(" this is electriccar class")

class petrolcar:
    def show2(self):
        print("this is petrolcar class")

class hybridcar(electricCar , petrolcar):
    pass


obj = hybridcra()
obj.show()
obj.show2()


class A:
    def dhow show_a(Self):
        print("this is A class")

class B(A):
    def show_b(self):
        print("this is B class")

class C(A):#hiearichal inheritance
    def show_c(self):  
        print ("this is C class")

classD(B,C): #multiple  inheritance
    pass