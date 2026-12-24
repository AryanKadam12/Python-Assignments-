def Grade(Marks):
    if Marks>=0 and Marks<=49:
        print("fail")

    elif Marks>=50 and Marks<=59:
        print("Second class")

    elif Marks>=60 and Marks<=74:
        print("First Class")

    else:
        print("Distinction")
    
    
def main():
    M = int(input("Enter Marks:"))
    Grade(M)

if __name__ == "__main__":
    main()