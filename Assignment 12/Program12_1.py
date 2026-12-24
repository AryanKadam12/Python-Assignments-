def Checkalphabet(A):
    if A == "a" or A == "e" or A == "i" or A == "o" or A == "u":
        print("Alphabet is vowel")
    else:
         print("Alphabet is consonant")


def main():
    Alpha = input("Enter a Alphabet :")
    Checkalphabet(Alpha)


if __name__ == "__main__":
    main()
