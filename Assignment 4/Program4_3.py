lst = [10,20,30]
tpl = (10,20,30)

lst[0] = 100 #list is mutable
tpl[0]= 100  #This will give me error becoz tuple is immutable 

print(lst)
print(tpl)
