
########################### Generate all Subset #######################

# The result must not contain duplicate subsets.

# Input: nums = [1, 2, 3]

# Output: [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]

#######################################################################

def binarybit(array, nums, index, results):

    if index == len(nums):
        temp = []
        for i in range(len(nums)):
            if nums[i] == 1:
                temp.append(array[i])
        results.append(temp)
        return

    nums[index] = 0
    binarybit(array, nums, index+1, results)

    nums[index] = 1
    binarybit(array, nums, index+1, results)


n = 3
nums = [0]*3
results = []
binarybit([1,2,3],nums, 0, results)
print(results)
