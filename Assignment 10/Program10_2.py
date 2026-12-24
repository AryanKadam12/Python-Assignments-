def SUM(No):
    Sum = 0
    for i in range(0,No+1):
        Sum = Sum + i
    return Sum    

def main():
    Value = int(input("Enter a number:"))
    result = SUM(Value)
    print("Sum of First ", Value, "Natural Numbers are :", result)

if __name__ == "__main__":
    main()