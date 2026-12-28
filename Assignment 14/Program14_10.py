
def main():
    No1 = int(input("Enter 1st Number :"))
    No2 = int(input("Enter 2nd Number :"))
    No3 = int(input("Enter 3rd Number :"))

    Max = lambda A,B,C : max(A,B,C)

    print("Maximum Number is :",Max(No1,No2,No3))

if __name__ == "__main__":
    main()