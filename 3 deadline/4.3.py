def binary_search(arr, taret):
    def search(left, right):
        if left > right:
            return -1
        mid = (left + right) // 2
        if arr[mid] == taret:
            return mid
        if taret < arr[mid]:
            return search(left, mid - 1)
        return search(mid + 1, right)
    return search(0, len(arr) - 1)
my_list = [10, 20, 30, 40, 50, 60, 70]
print(binary_search(my_list, 40))
print(binary_search(my_list, 99))