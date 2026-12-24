def Divisible(No):
    if No % 3 == 0 and No % 5 == 0:
        print("Divisible by 3 and 5")
    else:
         print("Not Divisible by 3 and 5")

def main():
    Value = int(input("Enter a Number:"))
    Divisible(Value)

if __name__ == "__main__":
    main()


