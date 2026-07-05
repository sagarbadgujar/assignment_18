def acceptNumbers():
    arr = []

    n = int(input("How many numbers? "))
    print("Enter numbers:")

    for i in range(n):
        no = int(input())
        arr.append(no)

    return arr


def frequency(arr, search):
    count = 0

    for i in arr:
        if i == search:
            count += 1

    return count


def main():
    data = acceptNumbers()

    print("List:", data)

    search = int(input("Enter number to search: "))

    ans = frequency(data, search)

    print(search, "occur", ans, "times")


if __name__ == "__main__":
    main()