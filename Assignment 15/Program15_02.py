def main():
    Data = list()
    Size = int(input("Enter No of Elements :"))
    print("Enter Elements :")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    F_Data = list(filter(lambda A : A%2 == 0 , Data))
    print("Even Numbers are :",F_Data)

if __name__ == "__main__":
    main()