def binary_search(arr, target):
    def helper(left, right):
        if left > right:
            return -1
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        if target < arr[mid]:
            return helper(left, mid - 1)
        return helper(mid + 1, right)
    return helper(0, len(arr) - 1)
my_list = [10, 20, 30, 40, 50, 60, 70]
print(binary_search(my_list, 40))
print(binary_search(my_list, 99))