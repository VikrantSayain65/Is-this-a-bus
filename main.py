class Vehicle: 
    def __init__(self, name, speed, max_mileage):
        self.name = name
        self.speed = speed
        self.max_mileage = max_mileage
class Bus(Vehicle):
    pass
School_Bus = Bus("School VOLVO" , 180 , 12)
print("Vehicle name: ",School_Bus.name,"and the top speed is: ",School_Bus.speed,"the mileage is: ",School_Bus.max_mileage)