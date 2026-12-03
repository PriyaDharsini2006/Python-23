# def student():
#     print("welcome")
#     print("Name: John Doe")
#     print("Age: 20")
#     print("Grade: A")

# student()


# x=greet   #assigning function to a variable
# x()


#wrapper function
# def outer(func):  
#     print("start")
#     def inner():
#         return func().upper()
#     return inner


# @outer
# def greet():
#     return "Hello students"


# print(greet()) 


# def twice(func):    
#     def wrapper(): 
#         func()       
#         func()    
#     return wrapper 


# @twice 
# def hi():    
#     print("Hi") 
# hi()