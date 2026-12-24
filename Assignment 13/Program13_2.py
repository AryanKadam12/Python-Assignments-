def Area(R,pi=3.14):
    return pi*R*R

def main():
    Radius = int(input("Enter Radius of circle:"))
    
    Ans = Area(Radius)
    print("Area of Circle is:", Ans)

if __name__ == "__main__":
    main()