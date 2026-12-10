def helper(s, index, prefix, results):

    # if len(s) == 0:
    #     results.append(prefix)
    #     return

    
    if index == len(s):
        results.append(prefix)
        return
        

    #remaining = s[:index] + s[index+1:]

    helper(s, index+1, prefix+s[index], results)
    
    helper(s, index+1, prefix, results)




def get_distinct_subsets(s):
    results = []
    s = "".join(sorted(s))
    helper(s, 0, "", results)
    return results


print(get_distinct_subsets("aab"))