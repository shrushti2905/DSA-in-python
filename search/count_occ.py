arr = [2, 5, 2, 8, 2, 9, 5]

key = 2
count = 0

for i in range(len(arr)):
    if arr[i] == key:
        count = count + 1

print("Occurrences:", count)