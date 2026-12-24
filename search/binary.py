def binary_search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid

        elif key > arr[mid]:
            low = mid + 1

        else:
            high = mid - 1

    return -1


arr = list(map(int, input("Enter sorted array elements: ").split()))
key = int(input("Enter element to search: "))

result = binary_search(arr, key)

if result == -1:
    print("Element not found")
else:
    print("Element found at index:", result)