
def fixed_offset(nums, k):
    left = 0
    right = k

    while right < len(nums):
        
        print(nums[left], nums[right])

        left = left + 1
        right = right + 1



fixed_offset([10, 20, 30, 40, 50, 60], 3)