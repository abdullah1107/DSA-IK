# def condition_violated(window_state, target_condition):
#     return window_state > target_condition

# def longest_valid_window(nums, target_condition):
#     n = len(nums)
#     left = 0
#     result = 0

#     # Window state (e.g: sum, character count map)
#     window_state = 0

#     # Right pointer expands the window
#     for right in range(n):

#         #Add nums[right] to window state
#         window_state += nums[right]# or update map

#         #Shrink window while condition is violated
#         while condition_violated(window_state, target_condition):
#             # Remove nums[left] from window state
#             window_state -= nums[left]
#             left = left + 1

#         #Process valid window
#         result = max(result, right - left - 1)
    
#     return result

def min_subarray(nums, target):

    left = 0
    total = 0
    result = float("inf")

    for right in range(len(nums)):

        # 1. Expand the window
        total += nums[right]

        # 2. Check if target is reached
        while total >= target:

            # 3. Calculate window length
            length = right - left + 1

            # 4. Save minimum length
            result = min(result, length)
            print("---",result)

            # 5. Shrink the window
            total -= nums[left]
            left += 1

    if result == float("inf"):
        return 0

    return result

nums = [2, 3, 1, 2, 4, 3]
target = 7
print(min_subarray(nums, target))





# # Longest window: sum is at most 4
# nums = [1, 2, 1, 0, 1, 1, 0]
# target_condition = 4
# print(longest_valid_window(nums, target_condition))  # 5