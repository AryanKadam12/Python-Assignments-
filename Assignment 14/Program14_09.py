def main():
    No1 = int(input("Enter 1st Number :"))
    No2 = int(input("Enter 2nd Number :"))

    Multi = lambda A,B : A*B

    print("Multiplication of two numbers is :",Multi(No1,No2))

if __name__ == "__main__":
    main()