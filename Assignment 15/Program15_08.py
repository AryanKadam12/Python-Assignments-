
def main():
    Data = list()
    Size = int(input("Enter No of Elements :"))
    for i in range(Size):
        Value = int(input())
        Data.append(Value)

    F_Data = list(filter(lambda No : No%3 == 0 and No%5 == 0 ,Data))
    print("Numbers Divisible By 3 abd 5 are : ",F_Data)

if __name__ == "__main__":
    main()

