def Factorial():
    No=int(input("Enter a number: "))
    result=1

    for i in range(1,No+1,1):
        result=result*i

    print("Factorial is:",result)

def main():
    Factorial()

if __name__ == "__main__":
    main()