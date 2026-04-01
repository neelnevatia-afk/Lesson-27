class Parrot:
   species = "bird" #class variable
   def __init__(self,name,age):
      self.name = name #instance variable
      self.age = age #instance variable
#creating an object
blu = Parrot("Blu",10)
red= Parrot("Red",15)
print("Blu is a {}".format(blu.__class__.species))
print("Red is also a {}".format(red.__class__.species))
print("{} is {} years old".format(blu.name,blu.age))
print("{} is {} years old".format(red.name,red.age))