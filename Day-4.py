# rainy=False
# if (rainy):
#     print("Take an umbrella")
# else:
#     print("No need to take an umbrella")



# marks=85
# if (marks>=90):
#     print("A+")
# elif (marks>=80):
#     print("A")
# elif (marks>=70):
#     print("B+")
# elif (marks>=60):
#     print("B")
# else:
#     print("Fail")


# username="admin"
# password="admin123"

# if(username=="admin"):
#     if(password=="admin"):
#         print("Login Successful")
#     else:
#         print("Incorrect Password")
# else:
#     print("Incorrect Username")



#range(start,stop,step)
#range(stop)

#range(start,stop)

#(start,stop-1)
# for i in range(1,10,2):
#     print(i)


# li=[1,2,3,4,5]
# for i in li:
#     print(i)


# for i in range(10,1,-2):
#     print(i)


# i=0
# while True:
#     if(i==5):
#         i+=1
#         continue
#     if(i==10):
#         break
#     print(i)
#     i+=1


# for i in range(1,3):
#     for j in range(1,3):
#         print(i,j)


# i=0
# while(i<5):
#     print(i)
#     i+=1

# print("Hello")


#Functions
# def func_name():
#     print("Hello World")

# func_name()

# def func_name():
#     return "Hello World"

# a=func_name()
# print(a)


# def add(a,b):  #---->parameters
#     return a+b

# a=add(2,3)  #---->arguments
# print(a)



#lambda function
# square=lambda a:a*2

# print(square(5))


#Recursion 
# def count(n):
#     if(n==0):   #Base case
#         break   #can be used only within a loop
#     print(n)
#     count(n-1)  #Recursive case   count(4)   count(3)  

# count(5)