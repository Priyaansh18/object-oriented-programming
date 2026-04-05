class parrot:
    species="bird"

    def __init__(self,name,age):
        self.name=name
        self.age=age

blu= parrot("blu",10)
woo= parrot("woo",15)

print(f"parrot is a {blu.species}")
print(f"blu is a {blu.name}")

class car:
     def __init__(self,brand,speed):
         self.brand=brand
         self.speed=speed

BMW= car("BMW",240)
Audi= car("audi",220)

print(BMW.brand)
print(Audi.brand)