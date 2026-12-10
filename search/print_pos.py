arr = [5, 10, 15, 20, 25]

key = 20

for i in range(len(arr)):
    if arr[i] == key:
        print("Position:", i + 1)
        break
else:
    print("Not found")