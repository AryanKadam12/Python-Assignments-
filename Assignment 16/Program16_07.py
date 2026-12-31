def Div5(No):
    return No%5 == 0

def main():
    num = int(input("Enter a Number :"))
    print(Div5(num))


if __name__ == "__main__":
    main()