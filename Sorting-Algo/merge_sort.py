def mergeSort(nums):
    if len(nums) <= 1:
        return nums

    mid = len(nums) // 2

    left = mergeSort(nums[:mid])
    right = mergeSort(nums[mid:])

    result = []
    
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    return result + left[i:] + right[j:]




print(mergeSort([8,2,4,5,1,3]))