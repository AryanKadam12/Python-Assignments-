def Factorial(No):
    Result = 1
    for i in range(1,No+1):
        Result = Result*i
    return  Result 

def main():
    Value = int(input("Enter a number:"))
    Ans = Factorial(Value)
    print("Factorail of", Value , 'is' , Ans)

if __name__ == "__main__":
    main()