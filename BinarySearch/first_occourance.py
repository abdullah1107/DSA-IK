
def first_occurrence(nums, target):

    left = 0
    right = len(nums) - 1

    result = 9999

    while left <= right:

        mid = (left + right) // 2

        if target > nums[mid]:
            left = mid + 1
        elif target == nums[mid]:
            result = mid
            right = mid - 1
        else:
            right = mid - 1
    
    return result





print(first_occurrence([1, 1, 2, 2, 4, 4], 4))