# class Father:   #Parent,Base
#     def house(self):
#         print("Father owns a house")

# class Mother:   #Parent,Base
#     def house(self):
#         print("Mother owns a bike")

# class Son(Father, Mother):  #derived,Child
#     def car(self):
#         print("Son owns a car")


# s1=Son()
# s1.house()


# class GrandFather:
#     def house(self):
#         print("GrandFather owns a house")


# class Father(GrandFather):
#     def bike(self):
#         print("Father owns a bike")


# class Son(Father):
#     def car(self):
#         print("Son owns a car")


# s1=Son()
# s1.car()
# s1.bike()
# s1.house()



# class Animal:
#     def eat(self):
#         print("Animal is eating")

# class Dog(Animal):
#     def bark(self):
#         print("Dog is barking")

# class Cat(Animal):
#     def meow(self):
#         print("Cat is meowing")

# class Cow(Animal):
#     def moo(self):
#         print("Cow is mooing")


# d1=Dog()
# c1=Cat()
# e1=Cow()

# d1.eat()
# d1.bark()

# c1.eat()
# c1.meow()

# e1.eat()
# e1.moo()




# class Parent:
#     def __init__(self):
#         print("This is a parent class constructor")

#     def display(self):
#         print("This is a parent class")

# class Child(Parent):
#     def __init__(self):
#         super().__init__()
#         print("This is a child class constructor")

#     def display(self):   
#         # super().display()    #overriding
#         print("This is a child class")

# obj=Child()



# class Animal:
#     def sound(self):
#         print("Animal makes a sound")

# class Dog(Animal):
#     def sound(self):
#         print("Dog barks")


# class Cat(Animal):
#     def sound(self):
#         print("Cat meows")

# class Cow(Animal):
#     def sound(self):
#         print("Cow moos")


# dog = Dog()
# cat = Cat()
# cow = Cow()

# dog.sound()
# cat.sound()
# cow.sound()

# # print(Dog())


# class calculator:
#     def add(self,a,b,c=0,d=0):
#         return a+b+c+d

    
# calculator1=calculator()
# result=calculator1.add(10,20,30)
# print(result)


class Number:
    def __init__(self,value):
        self.value=value

    def __add__(self,otherobj):
        return self.value + otherobj.value

n1=Number(10)
n2=Number(20)

print(n1+n2)