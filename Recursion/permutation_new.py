# def subset(s, prefix, index, results):
#     if index == len(s):
#         temp = ""
#         for i in range(len(prefix)):
#             if prefix[i] == 1:
#                 temp+= s[i]
#         results.append(temp)
#         return
    
#     prefix[index] = 0
#     subset(s, prefix, index+1, results)
    
#     prefix[index] = 1
#     subset(s, prefix, index+1, results)




# def generate_all_subsets(s):
#     perfix = [0]*len(s)
#     results = []
#     subset(s, perfix, 0, results)
#     return results

# print(generate_all_subsets("xy"))

def permutation(arr, index, prefix, results):
    
    
    if len(arr) == 0:
        results.append(prefix)
        return
    
    if index == len(arr):
        return
    
    
    remaining = arr[ :index] + arr[index+1: ]
    #include
    permutation(remaining, 0, prefix + [arr[index]], results)
    
    
    #exclude
    permutation(arr, index+1, prefix, results)




def get_permutations(arr):
    results = []
    # prefix = [0]*len(arr)
    # index = 0
    permutation(arr, 0, [], results)
    return results


print(get_permutations([1,2,3]))