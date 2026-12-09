import pandas as pd

# a=np.array([1,2,3,4,5])
# print(type(a))
# print(a.ndim)
#          #   0 1 2
# b=np.array([[1,2,3],  #0
#             [4,5,6],  #1
#             [7,8,9]   #2
#         ])
# print(b.ndim)
# print(b.shape)
# print(b.size)

# print(b[1:,1:])

# [[5,6],
#  [8,9]]



# a=np.zeros(5)
# b=np.ones((3,3))
# print(a)
# print(b)

# c=np.arange(1,10,2)
# print(c)


data = { 
    "Name": ["Priya", "Arun", "Kumar", "Divya"], 
    "Age": [20, 21, 19, 20], 
    "Marks": [85, 90, 78, 95] 
} 
df = pd.DataFrame(data) 
# print(df)

# print(df.tail(2))
print(df[['Name','Age']])