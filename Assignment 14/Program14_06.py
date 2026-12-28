def main():
    No = int(input("Enter a number :"))

    CheckOdd = lambda No : No%2 == 1

    print("Is Number Odd :",CheckOdd(No))

if __name__ == "__main__":
    main()