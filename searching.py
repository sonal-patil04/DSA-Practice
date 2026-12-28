def linear_search(a, key):
    for i in range(len(a)):
        if a[i]==key:
            return i
    return -1


def binary_search(a, key):
    low = 0
    high = len(a) - 1

    while low<=high:
        mid = (low+high)//2

        if a[mid]==key:
            return mid
        elif key<a[mid]:
            high = mid - 1
        else:
            low = mid + 1

    return -1

cnt = int(input("Enter length of array: "))

a=[]

for i in range(cnt):
    num = int(input("Enter a number: "))
    a.append(num)


while True:
    print("\n ----MENU-----")
    print("1. Linear Search")
    print("2. Binary search")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        key = int(input("Enter a number to be found: "))
        
        result = linear_search(a, key)
        if result!=-1:
            print("Element is found at position ", result+1)
        else:
            print("Element not found")

    elif choice == 2:
        a.sort()
        print("Sorted array: ", a)
        key = int(input("Enter a number to be found: "))
        result = binary_search(a, key)

        if result!=-1:
            print("Element is found at position: ", result+1)
        else:
            print("Element not found")


    elif choice==3:
        print("Program terminated")
        break

    else:
        print("Invalid choice")

