# def binary_search(a, key):
#     low=0
#     high=len(a)-1

#     while low<=high:
#         mid = (low+high)//2

#         if a[mid] == key:
#             return mid
#         elif key<a[mid]:
#             high = mid-1
#         else:
#             low = mid + 1

#     return -1


# cnt = int(input("Enter length of an array: "))

# a =[]

# for i in range(cnt):
#     num = int(input("Enter a number: "))
#     a.append(num)

# a.sort()
# print(a)
# key = int(input("Enter an element to find: "))

# result = binary_search(a, key)

# if result!=-1:
#     print("Element is found at position: ", result + 1)
# else:
#     print("Element not found")
        



