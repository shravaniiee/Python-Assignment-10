def EvenNumbers():
    No=int(input("Enter a number:"))

    print("Even numbers till",No,"are:")

    for i in range(2,No+1,2):
        print(i)


def main():
    EvenNumbers()



if __name__ == "__main__":
    main()