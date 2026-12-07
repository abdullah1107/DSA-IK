
def counting_sort(nums):
    if not nums:
        return []

    count = [0] * (max(nums) + 1)
    # print(count)
    for num in nums:
        count[num] +=1

    # print(count)

    results = []
    for i in range(len(count)):
        for j in range(count[i]):
            results.append(i)

    return results

   

def counting_sortDist(nums):
    if not nums:
        return []

    count = {}

    for num in nums:
        count[num] = count.get(num, 0) + 1


    results = []
    

    for num in range(min(nums), max(nums) + 1):
        for i in range(count.get(num, 0)):
            results.append(num)

    return results



print(counting_sortDist([7,2,1,8,2,3,5,1,4]))


# print(counting_sort([7,2,1,8,2,3,5,1,4]))
