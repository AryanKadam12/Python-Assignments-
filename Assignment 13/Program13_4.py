def Binary(No):
    while No > 0: #repeat until o
        result = No % 2  #stores remainder
        print(result)
        No = No // 2     #floor divisio  by 2


def main():
    num = int(input("Enter a number"))
    Binary(num)

if __name__ == "__main__":
    main()