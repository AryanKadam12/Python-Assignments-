def Cube(A):
    return A*A*A

def main():
    No = int(input("Enter a Number"))
    Result = Cube(No)
    print("Cube of number is:",Result)

if __name__ == "__main__":
    main()