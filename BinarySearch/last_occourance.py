def last_occurrence(nums, target):

    left = 0
    right = len(nums) - 1

    result  = -1

    while left <= right:
        mid  = (left + right) // 2

        if target == nums[mid]:
            result = mid
            left = mid + 1
        elif target < nums[mid]:
            right = mid - 1
        else:
            left = mid + 1

    return result




print(last_occurrence([1, 2, 2, 2, 3, 4], 2))