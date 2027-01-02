def Prime(No):

    if No<=1:
        print("Number is Not prime")

    for i in range(2,No):
        if No%i == 0:
            print("Number is Not prime")
            return
    
    print("Number is Prime")

def main():
    num = int(input("Enter A number "))
    Prime(num)

if __name__ == "__main__":
    main()


