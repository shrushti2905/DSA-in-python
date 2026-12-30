arr = list(map(int, input("Enter values: ").split()))

swaps = 0
com = 0
par = 0

def partition(arr, low, high):
    global swaps, com, par

    pivot = arr[low]
    i = low + 1
    j = high

    par += 1

    while i <= j:

        com += 1
        while i <= high and arr[i] >= pivot:
            i += 1

        com += 1
        while arr[j] < pivot:
            j -= 1

        if i < j:
            arr[i], arr[j] = arr[j], arr[i]
            swaps += 1

    arr[low], arr[j] = arr[j], arr[low]
    swaps += 1

    return j


def quick_sort(arr, low, high):

    if low < high:
        p = partition(arr, low, high)

        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)


quick_sort(arr, 0, len(arr) - 1)

print("Descending Order:", arr)
print("Swaps:", swaps)
print("Comparisons:", com)
print("Partitions:", par)