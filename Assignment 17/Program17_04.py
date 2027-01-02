def main():
    No = int(input("Enter a number :"))
    result = 0
    for i in range(1,No+1):
        if No % i == 0:
            result = result + i
    
    print("Addition of factors is :",result)
    

if __name__ == "__main__":
    main()