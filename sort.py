a = [17,11,12,5,14,9,6,16,4,10,1,19,13,15,0,2,3,18,7,8]
# a.sort()
# print(a)

def selection_sort(arr):
    n = len(arr)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr

sorted_a = selection_sort(a)
print(sorted_a)