def Area(A,B):
    return A*B

def main():
    Len = int(input("Enter Length of rectangle:"))
    Bre = int(input("Enter Breadth of rectangle:"))
    Ans = Area(Len,Bre)
    print("Area of rectangle is:", Ans)

if __name__ == "__main__":
    main()
