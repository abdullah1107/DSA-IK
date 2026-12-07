
# Insertion Sort = Pick Key + Compare Backward + Shift Right + Insert
def insertion_sort(nums):
    
    if not nums:
        return []

    # 5, 3, 1, 4, 2

    for index in range(1,len(nums)):

        j = index - 1 
        key = nums[index]

        while j>=0 and key<nums[j]:
            nums[j+1] = nums[j]
            j -= 1
        
        nums[j + 1] = key

    return nums




print(insertion_sort([6,8,5, 3, 9, 4, 2, 1]))