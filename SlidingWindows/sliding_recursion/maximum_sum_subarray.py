# Input: nums = [2, 1, 5, 1, 3, 2], k = 3
# Output: 9
# Explanation: [5, 1, 3]


def slidingwindow(nums, index, k, current_sum):

    if k==0:
        return current_sum
    
    return slidingwindow(nums, index+1, k-1, current_sum+nums[index])

    

def sum_maximum_subarray(nums, k):

    maximum_sum = 0

    for i in range(len(nums)- k +1):
        current_sum = slidingwindow(nums, i, k, 0)
        maximum_sum = max(current_sum, maximum_sum)
    
    return maximum_sum
 

print(sum_maximum_subarray([2, 1, 5, 1, 3, 2], 3))

