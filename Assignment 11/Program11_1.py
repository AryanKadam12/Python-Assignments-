def main():
    No = int(input("Enter a number:"))

    if No <= 1:
        print("Not a prime No")

    else:
        for i in range(2,No):
            if No % i == 0:
                print("Not a prime No")
                break
        else:
         print("No is prime")
        
if __name__ == "__main__":
    main()
