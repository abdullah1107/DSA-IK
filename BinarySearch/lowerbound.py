def lower_bound(nums, target):
    left = 0
    right = len(nums) - 1


    while left <= right:
        mid = (left + right) //2 

        if target < nums[mid]:
            right = mid - 1
        else:
            left = mid + 1

    return left
# print(lower_bound([1, 3, 5, 5, 7, 9], 4))



# Keywords: Strictly greater than target, next greater element in a sorted array, upper boundary.

def upper_bound(nums, targer):
    left  = 0
    right = len(nums)

    while left < right:
        mid  = (left + right) // 2

        if targer < nums[mid]:
            right = mid 
        else:
            left = mid + 1
            

    return left


# print(upper_bound([1, 3, 5, 5, 7, 9], 5))      
# 
# 
def find_fibonacci(n):
    d = [0] * (n + 1)
    d[0] = 0
    d[1] = 1
    for i in range(2, n+1):
        print(i)
        d[i] = d[i-1] + d[i-2]
    
    return d[n] 


print(find_fibonacci(2))

