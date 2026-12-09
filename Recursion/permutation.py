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


#permutation([1,2,3], 0, [], [])


def all_permutation(arr, index, prefix, results):
    
    # Successful permutation
    if len(arr) == 0:
        results.append(prefix)
        return

    # No more choices
    if index == len(arr):
        return

    # Include
    remaining = arr[:index] + arr[index + 1:]

    all_permutation(remaining, 0, prefix + [arr[index]], results)

    # Exclude
    all_permutation(arr, index + 1, prefix, results)


results = []

all_permutation([1, 2, 3], 0, [], results)

print(results)

    
