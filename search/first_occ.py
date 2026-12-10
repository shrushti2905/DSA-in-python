arr = [10, 20, 30, 20, 40, 20]

key = 20

for i in range(len(arr)):
    if arr[i] == key:
        print("First occurrence:", i)
        break