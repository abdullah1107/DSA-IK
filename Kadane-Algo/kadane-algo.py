#Kadane's Algorithm is used to find the maximum sum of a contiguous subarray within an array.


def max_subarray(nums):
    current_sum = nums[0]
    max_sum = nums[0]

    for i in range(1, len(nums)):
        current_sum = max(nums[i], current_sum + nums[i])
        max_sum = max(max_sum, current_sum)

    return max_sum


###########################################second################################

def max_sub(nums, index, results, max_sum):
    
    if index == len(nums):
        return max_sum

    if results < 0:
        results = 0

    if max_sum<results:
        max_sum = results

    #results = max(nums[index], results + nums[index])

    #max_sum = max(max_sum, results)

    #results += nums[index]

    return max_sub(nums, index+1, results+nums[index], max_sum)
    
print(max_sub([-2, 1, -3, 4, -1, 2, 1, -5, 4], 0, 0, 0))


#print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))