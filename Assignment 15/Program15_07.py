from functools import reduce
def main():
    Data = list()
    Size = int(input("Enter No of Elements :"))
    for i in range(Size):
        Value = input()
        Data.append(Value)

    F_Data = list(filter(lambda A :len(A)>=5 ,Data))
    print("Names having more than 5 length : ",F_Data)

if __name__ == "__main__":
    main()

