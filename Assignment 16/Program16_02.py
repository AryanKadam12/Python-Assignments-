def ChkNum(No):
    return No%2 == 0

def main():
    num = int(input("Enter a Number :"))
    Ans = ChkNum(num)

    if (Ans == True):
        print("Even Number")

    else:
        print("Odd Number")

if __name__ == "__main__":
    main()