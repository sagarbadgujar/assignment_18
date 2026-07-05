import MarvellousNum

def acceptNumbers():
    arr = []

    n = int(input("Enter number of elements: "))
    print("Enter elements:")

    for i in range(n):
        no = int(input())
        arr.append(no)

    return arr


def addPrime(arr):
    sum = 0

    for i in arr:
        if MarvellousNum.ChkPrime(i):
            sum = sum + i

    return sum


def main():
    data = acceptNumbers()

    ans = addPrime(data)

    print("Addition of prime numbers is:", ans)


if __name__ == "__main__":
    main()