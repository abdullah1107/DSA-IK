
def combination_sum(array, index, target, prefix, results):
    
    # Successful combination
    if target == 0:
        results.append(prefix)
        return

    # Invalid combination
    if target < 0 or index == len(array):
        return

    # Include (reuse allowed)
    combination_sum(array, index, target - array[index], prefix+[array[index]], results)


    # Exclude
    combination_sum(array, index+1, target, prefix, results)




results = []

combination_sum([2, 3, 5], 0, 8, [], results)

print(results)