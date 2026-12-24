def MultiplicationTable():
    No=int(input("Enter a number: "))

    for i in range(1,11,1):
        print(No*i)


def main():
    MultiplicationTable()

if __name__ == "__main__":
    main()