def Odd(No):
    for i in range(1,No+1):
        if i % 2 == 1:
           print(i)
    

def main():
    value = int(input("Enter a number:"))
    Odd(value)
    

if __name__ == "__main__":
    main()