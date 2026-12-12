def helper(arr, prefix, index, target, results):
    
    if target == 0:
        results.append(prefix)
        return
    
    if target < 0 or index == len(arr):
        return
    
    #include
    helper(arr, prefix+[arr[index]], index+1, target-arr[index], results)
    
    #exclude
    helper(arr, prefix, index+1, target, results)
    





def generate_all_combinations(arr, target):
    results = []
    helper(arr, [], 0, target, results)
    # Write your code here.
    return results


print(generate_all_combinations([1,2,3], 3))