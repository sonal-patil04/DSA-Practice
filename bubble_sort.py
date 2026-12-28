def bubble_sort(a):
    n= len(a)
    comparisons = 0
    swaps = 0
    for i in range(n):
        for j in range(0, n-i-1):
            comparisons = comparisons + 1

            if a[j]>a[j+1]:
                temp = a[j]
                a[j]=a[j+1]
                a[j+1]= temp

                swaps = swaps + 1

    return comparisons, swaps

cnt = int(input("Length: "))

a = []

for i in range(cnt):
    num = int (input("number: "))
    a.append(num)


comparisons, swaps = bubble_sort(a)


print("Sorted array: ", a)
print("Comparisons: ", comparisons)
print("Swaps: ", swaps)