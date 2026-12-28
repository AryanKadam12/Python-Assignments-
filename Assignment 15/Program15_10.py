def main():
    Data = list()
    Size = int(input("Enter No of Elements :"))
    for i in range(Size):
        Value = int(input())
        Data.append(Value)

    F_Data = list(filter(lambda No : No%2 == 0 ,Data))
    Result = len(F_Data)
    print("Count of all even Numbers : ",Result)

if __name__ == "__main__":
    main()

