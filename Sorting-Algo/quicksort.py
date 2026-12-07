
def quick_sort(nums):
    
    if len(nums) == 1:
        return nums

    pivot = nums[-1]   # last element 

    left =[]
    right = []
    middle = []

    for num in nums:
        if pivot > num:
            left.append(num)
        elif pivot<num:
            right.append(num)
        else:
            middle.append(num)

    return quick_sort(left) + middle + quick_sort(right)





print(quick_sort([5,3,8,1,2,7,4]))