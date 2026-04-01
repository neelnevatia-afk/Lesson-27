class Vehicle:
    def  __init__(self,maxspeed,mileage):
        self.max_speed=maxspeed
        self.mileage=mileage
object1=Vehicle(150,10)
print("Max Speed:",object1.max_speed)
print("Mileage:",object1.mileage)