# file=open("data.txt","r")

# # # file.write("Hello World.\n")
# # # file.close()

# content=file.read()
# print(content)
# file.close()
# print(file.closed)


# with open("data2.txt","w") as file:
#     file.write("Hello World.\n")
#     file.write("This is a test file.\n")
#     file.write("It contains multiple lines of text.\n")


# with open("data2.txt","r") as file:
#     print(file.readline())
#     print(file.readline())


# with open("data2.txt","r") as file:
#     # print(file.readlines())
#     for i in file.readlines():
#         print(i)

# print(file.closed)  



# list=["Apple\n","Banana\n","Cherry\n","Date\n","Elderberry\n"]
# with open("data.txt","a") as file:
#     file.writelines(list)


# with open("a.txt", "w") as f:   
#     f.write("Hi\n") 
# with open("a.txt", "w") as f:    
#     f.write("Bye\n") 
# with open("a.txt") as f:    
#     print(f.read())