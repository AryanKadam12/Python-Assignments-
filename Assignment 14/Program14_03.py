
def main():
    No1 = int(input("Enter 1st Number :"))
    No2 = int(input("Enter 2nd Number :"))

    Max = lambda No1 , No2 : max(No1,No2)

    print("Maximum Number is :",Max(No1,No2))

if __name__ == "__main__":
    main()