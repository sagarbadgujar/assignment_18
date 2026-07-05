def acceptNumbers():
    arr = []

    n = int(input("How many numbers? "))
    print("Enter numbers:")
    for i in range(n):
        no = int(input())
        arr.append(no)

    return arr


def maximum(arr):
    maxNo = arr[0]

    for i in arr:
        if i > maxNo:
            maxNo = i

    return maxNo


def main():
    data = acceptNumbers()

    print("List:", data)

    ans = maximum(data)
    print("Maximum number:", ans)


if __name__ == "__main__":
    main()