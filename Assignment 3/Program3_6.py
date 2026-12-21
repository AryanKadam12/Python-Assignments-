from sys import getsizeof

def main():
    A = None
    A = input("Enter a variable")

    print(type(A))
    
    print(id(A))
    
    print(getsizeof(A))
  

if __name__ == "__main__":
    main()    