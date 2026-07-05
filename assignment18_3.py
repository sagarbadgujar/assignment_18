def acceptNumbers():
    arr = []

    n = int(input("How many numbers? "))
    print("Enter numbers:")
    for i in range(n):
        no = int(input())
        arr.append(no)

    return arr


def minimum(arr):
    minNo = arr[0]

    for i in arr:
        if i < minNo:
            minNo = i

    return minNo


def main():
    data = acceptNumbers()

    print("List:", data)

    ans = minimum(data)
    print("Minimum number:", ans)


if __name__ == "__main__":
    main()