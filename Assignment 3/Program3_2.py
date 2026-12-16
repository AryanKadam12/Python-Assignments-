#Function with parameter 
def Addition(No1,No2):
    Result = 0
    Result = No1 + No2
    return Result 
#Function without paramerter 
def Subtraction():
    a = 12
    b = 23
    return a-b

def main():
    Sum = Addition(10,20)   #accepts arguments
    print("Addition is ",Sum)

    Dif = Subtraction()     #does not accepts arguments
    print("Subtraction is",Dif)


if __name__ == "__main__":
    main()    
        


