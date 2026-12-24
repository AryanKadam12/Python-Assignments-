def PrimeNo(N):
    Sum = 0
    for i in range(1,N):
        if (N%i == 0):
          Sum = Sum + i

    if (Sum == N ):
        print("Number is perfect")

    else:
        print("Not a Perfect Number")

def main():
    No = int(input("Enter a number:"))
    PrimeNo(No)

if __name__ == "__main__":
    main()