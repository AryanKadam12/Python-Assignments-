x = [10,20,30,40] 
b= bytes(x) #stores x values as a bytes 
print (b[2]) #it will print 30 

b[1] = 50 #it will prodyce type erroe becoz bytes is immutable as we cannot modigy any values in bytes
print(b[1])
