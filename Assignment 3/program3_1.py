def Multiplication(No1,No2):
    Result = 0
    Result = No1*No2
    return Result

def main():
    value1 = int(input("Enter 1st No"))
    value2 = int(input("Enter 2nd No"))

    Ans = Multiplication(value1,value2)
    print("Multiplication is",Ans)

if __name__ == "__main__":
    main()  


 
