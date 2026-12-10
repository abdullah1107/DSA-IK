def helper(n, k, index, prefix, results):
    
    if k == 0:
        results.append(prefix)
        return
    
    if index == n:
        return
    
    #include
    helper(n, k-1, index+1, prefix+[index+1], results)
    
    #exclude
    helper(n, k, index+1, prefix, results)





def find_combinations(n, k):
    prefix = []
    results = []
    helper(n, k, 0, prefix, results)
    return results


print(find_combinations(5, 2))