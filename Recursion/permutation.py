# nums = [1, 2, 3]

# [
#     [1, 2, 3],
#     [1, 3, 2],
#     [2, 1, 3],
#     [2, 3, 1],
#     [3, 1, 2],
#     [3, 2, 1]
# ]

# permutation on number = 3! = 6

def permutation(array, index, prefix, results):
    
    if index == len(array):
        print(prefix)
        return

    for i in range(len(array)):
        if array[i] not in prefix:
            permutation(array, index+1, prefix+[array[i]],results)


permutation([1,2,3], 0, [], [])

    
