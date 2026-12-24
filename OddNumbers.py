def OddNumbers():
    No=int(input("Enter a number:"))

    print("Odd numbers till",No,"are:")

    for i in range(1,No+1,2):
        print(i)


def main():
    OddNumbers()



if __name__ == "__main__":
    main()