
def main():
    No1 = int(input("Enter 1st Number :"))
    No2 = int(input("Enter 2nd Number :"))

    Min = lambda No1 , No2 : min(No1,No2)

    print("Minimum Number is :",Min(No1,No2))

if __name__ == "__main__":
    main()