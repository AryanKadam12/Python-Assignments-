Student = {"Name" : "Aryan" , "Age" : 21 , "Marks" : 90}  #rep in key value pair 
print(Student)

del Student["Marks"]
print("After delete operation ", Student)   #Keys are immutable thus we cannot chnge the key 

Marks = {1: 20 , 2 : 30 , 1 : 40}
print(Marks[1])
#we we use duplicate keys(1) then it will only show one value (40)