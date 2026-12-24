def Addition(No1,No2):
    return No1 + No2

def Subtraction(No1,No2):
    return No1 - No2

def Multiplication(No1,No2):
    return No1 * No2

def Division(No1,No2):
    return No1/No2

def main():
    Value1 = int(input("Enter a Number :"))
    Value2 = int(input("Enter a Number :"))

    Add = Addition(Value1,Value2)
    print("Addition is:",Add)

    Sub = Subtraction(Value1,Value2)
    print("Subtraction is:",Sub)

    Multi = Multiplication(Value1,Value2)
    print("Multiplication is:",Multi)

    Div = Division(Value1,Value2)
    print("Division is:",Div)

if __name__ == "__main__":
    main()