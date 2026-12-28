def main():
    No = int(input("Enter a number :"))

    CheckEven = lambda No : No%2 == 0

    print("Is Number Even :",CheckEven(No))

if __name__ == "__main__":
    main()