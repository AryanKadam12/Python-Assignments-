from sys import getsizeof
List = [10,20,30,40]
tuple = (10,20,30,40)

#Mutability
List[1]=50   #change 20 into 50 
print(List)

#[1]=50 does not change value beacuse it is immutable 
print(tuple)

#memory 
print(getsizeof(List)) #list uses more memory than tuple 
print(getsizeof(tuple)) 

#Performance 
List.append(60)  #list performs various operations ike append, update,remove acess etc 
List.remove(10)
List[3] = 70
print("After operations " ,List)

print(tuple[2]) #but it tuple we only access the data

#Use cases
#List - students marks, employee name, playlist etc
#tuple - DOB , RGB values 



 