def main():
    Data = []

    Size = int(input("Enter No of Elements :"))

    print("Enter the Elements")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    M_Data = list(map(lambda A : A*A , Data))
    print("Squares of given number is :", M_Data)


if __name__ == "__main__":
    main()
