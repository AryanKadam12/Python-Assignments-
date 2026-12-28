from functools import reduce
def main():
    Data = []

    size = int(input("Enter No of Elements :"))
    print("Enter All Elements")
    for i in range(size):
        No = int(input())
        Data.append(No)

    R_Data = reduce(lambda A,B : max(A,B),Data)
    print("Maximum number is :",R_Data)

if __name__ == "__main__":
    main()