
# def opposite_direction_template(nums):
    
#     left = 0
#     right = len(nums) - 1

#     while left < right:

#         # Calcualte or check current state
#         #current = calculate_something(nums, left, right)

#         if found_answer(current, nums, left, right):
#             # Process and possibily return
#             return

#         elif need_to_increse_value(current, nums, left, right):
#             left += 1
#         else:
#             right -=1



################################################################################


def opposite_direction(nums, target):
    left = 0
    right = len(nums)-1

    while left < right:
        total = nums[left] + nums[right]

        if total == target:
            return [left, right]

        if target > total:
            left +=1
        else:
            right -=1
    
    return []




print(opposite_direction([1, 2, 4, 6, 8], 10))



