
def min_subarray(nums, target):
    left = 0
    window_size_total = 0
    result = float("inf")

    for right in range(len(nums)):
        
        window_size_total +=nums[right]

        while window_size_total >= target:
            
            result = min(result, right - left + 1)

            window_size_total -=nums[left]

            left = left + 1

    if result == float("inf"):
        return 0
    
    return result







nums = [2, 3, 1, 2, 4, 3]
target = 7
print(min_subarray(nums, target)) 