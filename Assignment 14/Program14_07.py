def main():
    No = int(input("Enter a number :"))

    Divide5 = lambda No : No%5 == 0

    print("Is Number Divisible by 5 :",Divide5(No))

if __name__ == "__main__":
    main()