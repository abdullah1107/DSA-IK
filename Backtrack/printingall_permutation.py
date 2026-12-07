
# def get_binary_strings(string_s, prefix, index):
#     if index == len(string_s):
#         print(prefix)
#         return
#     for i in range(len(string_s)):
#         if string_s[i] not in prefix:
#             get_binary_strings(string_s, prefix + string_s[i], index+1)



# get_binary_strings("abc", "", 0)

# def permute(arr, prefix, index, results):
#     if index == len(arr):
#         results.append(prefix)
#         #print(prefix)
#         return
#     for i in range(len(arr)):
#         if arr[i] not in prefix:
#             permute(arr, prefix + [arr[i]], index+1, results)
    




# def get_permutations(arr):
#     results = []
#     permute(arr, [], 0, results)
    
#     return results


# print(get_permutations([1, 2, 3]))


##################################################

def printBinary(s, binary):
    
    results = []
    counter = 0
    for i in range(len(s)):
        if binary[i] == 1:
            results.append(s[i])
        if binary[i] == 0:
            counter +=1
            if counter == len(s):
                results.append("")
    return results
            
            
        



def subset(s, index, binary, results):
    
    if index == len(s):
        temp = ""

        for i in range(len(s)):
            if binary[i] == 1:
                temp += s[i]

        results.append(temp)
        return
    
    binary[index] = 0
    subset(s, index+1, binary, results)
    
    binary[index] = 1
    subset(s, index+1, binary, results)
        
    




def generate_all_subsets(s):
    """
    Args:
     s(str)
    Returns:
     list_str
    """
    # Write your code here.
    binary = [0]*len(s)
    results = []
    subset(s, 0, binary, results)
    return results

print(generate_all_subsets("xy"))