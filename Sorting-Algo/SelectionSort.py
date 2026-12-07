def selection_sort(nums):

    for i in range(len(nums)):
        min_index = i
        min_value = nums[i]
        for j in range(i+1, len(nums)):
            if nums[j] < min_value:
                min_value = nums[j]
                min_index = j
                nums[i],nums[min_index] = nums[min_index], nums[i]
    return nums




print(selection_sort([8,5, 3, 1, 4, 2,7,10,6]))
