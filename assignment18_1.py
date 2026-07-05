def acceptNumbers():
    arr = []

    n = int(input("How many numbers? "))
    print("Enter numbers:")
    for i in range(n):
        no = int(input())
        arr.append(no)

    return arr


def sumList(arr):
    total = 0

    for i in arr:
        total += i

    return total


def main():
    data = acceptNumbers()

    print("List:", data)

    ans = sumList(data)
    print("Sum =", ans)


if __name__ == "__main__":
    main()