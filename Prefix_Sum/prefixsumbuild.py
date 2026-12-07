
def build_prefix_sum(nums):
    if not nums:
        return []
    prefix_sum = [0]* len(nums)

    # print(prefix_sum)
    prefix_sum[0] = nums[0]

    for i in range(1, len(nums)):
        prefix_sum[i] = nums[i] + prefix_sum[i-1]

    return prefix_sum


def range_sum(prefix_sum, left, right):
    print(prefix_sum)
    return prefix_sum[right] - prefix_sum[left]



# print(build_prefix_sum([2, 4, 1, 3, 5]))
print(range_sum(build_prefix_sum([2, 4, 1, 3, 5]),1,4))