# print("start")
# print(10/0)
# print("end")



# print(int("10"))
# print(int("abc"))


# def convert(a):
#     try:
#         res=10/int(a)    #critical code
#     except ValueError :
#         print("Invalid value.")
#     except IndexError:
#         print("Index out of range.")
#     except ZeroDivisionError as e:
#         print(e)
#     else:
#         print(res)
#     finally:
#         print("This block will always execute.")


# # convert("5")
# convert("0")


# print("Program continues after exception handling.")

# try:   
#     x = int("5")    
#     print(x / 0) 
# except ValueError:    
#     print("A") 
# except ZeroDivisionError:    
#     print("B") 
# else:    
#     print("C") 
# finally:    
#     print("D")