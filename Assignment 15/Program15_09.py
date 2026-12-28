from functools import reduce
def main():
    Data = list()
    Size = int(input("Enter No of Elements :"))
    for i in range(Size):
        Value = int(input())
        Data.append(Value)

    R_Data = (reduce(lambda A,B : A*B ,Data))
    print("Multiplication of all number is : ",R_Data)

if __name__ == "__main__":
    main()

