def binary_search(arr, low, high, target):
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] > target:
        return binary_search(arr, low, mid - 1, target)
    else:
        return binary_search(arr, mid + 1, high, target)


# Example (dhyaan rahe: binary search ke liye list sorted honi chahiye)
nums = [2, 5, 8, 12, 16, 23, 38]
idx = binary_search(nums, 0, len(nums) - 1, 23)
print(idx)  # Output: 5