def SumNatural():
    No=int(input("Enter a number: "))
    result=0

    for i in range(1,No+1):
        result =result+i

    print("Sum of first",No,"natural number is:", result)


def main():
    SumNatural()


if __name__ == "__main__":
    main()