from functools import reduce
Data = []
Size = int(input("Enter No of Elements :"))
print("Enter All Elements ")

for i in range(Size):
    No = int(input())
    Data.append(No)

R_Data = reduce(lambda A,B :A + B,Data)
print("Addition of all number is :",R_Data)
