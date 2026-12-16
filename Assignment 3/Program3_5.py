def Hello():
    print("Hello Everyone")       

def Division(No1,No2):
    result = 0
    result = No1/No2
    return result 

def main ():
    Hello()                #print shows the output on display 
    Ans = Division(20,10)  #return value is stored in Ans variable 
    print("Division is;",Ans)

if __name__ == "__main__":
    main() 


