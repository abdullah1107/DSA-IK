
def classicbinary_search(nums, target):
    
    if len(nums)<0:
        return -1
    
    left = 0
    right = len(nums) - 1


    while left <= right:

        mid = (left + right) // 2

        if target < nums[mid]:
            right = mid -1
        elif target == nums[mid]:
            return mid
        else:
            left = mid + 1

    return - 1







print(classicbinary_search([1, 3, 5, 7, 9, 11], 7))





# nums = [1, 3, 5, 7, 9, 11]
# target = 7

# # Output: 3