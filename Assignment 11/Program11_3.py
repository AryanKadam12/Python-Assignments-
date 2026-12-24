def Sum(No):
    sum = 0
    for A in No:
        sum = sum + int(A)
    return sum 

def main():
    num = (input("Enter a Number:"))
    ans = Sum(num)
    print("Sum of digit is :", ans)

if __name__ == "__main__":
    main()