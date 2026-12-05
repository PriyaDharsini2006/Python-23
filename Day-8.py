class Father:   #Parent,Base
    def house(self):
        print("Father owns a house")


class Son(Father):  #derived,Child
    def car(self):
        print("Son owns a car")


s1=Son()
s1.car()
s1.house()