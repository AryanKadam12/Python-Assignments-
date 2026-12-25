def Reverse(No):
    Result = ""

    for i in str(No):
        Result = i + Result
    return Result
    
def main():
    num = (input("Enter a Number:"))
    ans = Reverse(num)
    if (num == ans):
        print("No is Palindrome")
    else:
         print("No is Not Palindrome")

    

if __name__ == "__main__":
    main()