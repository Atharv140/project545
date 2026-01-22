class Dog:
    species = "Dog"   # class variable

    def __init__(self, breed, age):   # instance variables
        self.breed = breed
        self.age = age

# two dog objects
dog1 = Dog("Labrador", 3)
dog2 = Dog("Pug", 2)

# display details
print(Dog.species, dog1.breed, dog1.age)
print(Dog.species, dog2.breed, dog2.age)
