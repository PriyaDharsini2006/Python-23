#public
# class Student:
#     def __init__(self):
#         self.name = "Priya"
#         self.age = 20

# class Child(Student):
#     def display(self):
#         print(self.name)
#         print(self.age)

# c1=Child()

# c1.display()
# print(c1.name)


# class Employee:
#     def __init__(self):
#         self._department = "IT"

#     def show_department(self):
#         print("Department:", self._department)
        
# class manager(Employee):
#     def display(self):
#         print("Manager's Department:", self._department)

# manager1 = manager()
# manager1.display()
# manager1.show_department()
# print(manager1._department)  



# class Employee:
#     def __init__(self):
#         self.__department = "IT"

#     def show_department(self):
#         print("Department:", self.__department)
        
# class manager(Employee):
#     def display(self):
#         print("Manager's Department:", self.__department)

# manager1 = manager()
# # manager1.display()
# print(manager1.__department)  



#Payment

class Payment:
    def pay(self,amount):
        pass

class CreditCardPayment(Payment):
    def pay(self,amount):
        print(f"Paid {amount} using Credit Card")

class UPIpayment(Payment):
    def pay(self,amount):
        print(f"Paid {amount} using UPI")



payment=UPIpayment()
payment.pay(1000)
