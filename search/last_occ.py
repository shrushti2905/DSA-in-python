arr = [10, 20, 30, 20, 40, 20]

key = 20
position = -1

for i in range(len(arr)):
    if arr[i] == key:
        position = i

print("Last occurrence:", position)