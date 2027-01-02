def Factorial(num):
    ret=1
    for i in range(num,0,-1):
        ret = ret*i
    return ret

def main():
    No = int(input("Enter a number :"))
    Ans = Factorial(No)
    print("Factorial of number", No ,"is :",Ans)

if __name__ == "__main__":
    main()