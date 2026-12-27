# arr = [10,30,25,67,54,36]

# key = int(input("Enter element to find: "))

# for i in range(len(arr)):
#     if arr[i]==key:
#         print("Key is found at position: ", i+1)
#         break
# else:
#         print("Element not found")





def linear_search(a, key):
    for i in range(len(a)):
        if a[i]==key:
            return i + 1
    return -1

cnt = int(input("Enter length for an array: "))
a=[]
for i in range(cnt):
    num = int(input("Enter a number: "))
    a.append(num)
key = int(input("Enter an element to find: "))
result = linear_search(a, key)
if result!=-1:
    print("Element is found at position: ", i+1)
else:
    print("Element not found")