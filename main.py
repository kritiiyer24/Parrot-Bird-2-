# # Write a program to create a class Parrot and perform the following tasks -

# Create a class variable species

# Create a constructor that has instance variables - name and age

# Create instance methods for this class named sing and dance, making them print a message.

# Create instances of class Parrot, passing arguments as well

# Print Class variable by accessing it

# Print Instance variables as well

class Parrot:
    def __init__(self,name,age):
        self.name=name
        self.age=age 
    def sing(self):
        print("My name is ",self.name)
        print("I am ",self.age, "years old ")
        print("I am singing")
    def dance(self):
        print("My name is ",self.name)
        print("I am ",self.age, "years old ")
        print("I am dancing")

a=Parrot("Kriti","15") 
a.sing()
a.dance()