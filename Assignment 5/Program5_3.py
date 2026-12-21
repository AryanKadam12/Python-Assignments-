b = bytes([65,66,67]) #it is immutable
print(b)

a = bytearray([65,66,67]) #it is mutable
a[0] = 68 #65 is changed to 68 
print(a[0]) #output is shown 