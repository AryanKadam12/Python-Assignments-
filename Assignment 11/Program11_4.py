def Reverse(No):
    for i in range(len(No)-1,-1,-1):
        print(No[i],end="")
    
def main():
    num = (input("Enter a Number:"))
    ans = Reverse(num)
    

if __name__ == "__main__":
    main()