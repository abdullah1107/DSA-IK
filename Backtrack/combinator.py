# def combinator(n):
#     if n == 1:
#         return [str(0),str(1)]
#     else:
#         previous_result = combinator(n-1)
#         results = []

#         for s in previous_result:
#             results.append(s + "0")
#             results.append(s+ "1")
#         return results

# # def finding_result(results):
    
# #     for s in results:
# #         path = []
# #         for i in range(len(s)):
# #             if s[i] == '1':
# #                 path.append(s)



# print(combinator(4))


# def printdata(array):
#     selectdata = []
#     for i in range(len(array)):
#         if array[i] == 1:
#             selectdata.append(i+1)
#     return selectdata



# def nchoose_kcombinator(array, index, n, k):
#     if index == n:
#         if k == 0:
#             return [printdata(array)]
#         return []
    
#     array[index] = 0
#     exclude = nchoose_kcombinator(array, index+1, n, k)
    
    
#     array[index] = 1
#     include = nchoose_kcombinator(array, index+1, n, k-1)
    

#     return include + exclude
    





# def find_combinations(n, k):
#     tests = nchoose_kcombinator([0]*n, 0, n, k)
#     return tests



# print(find_combinations(5,2))


def binary_string(n, st):
    if n == 0:
        return [st]
    else:
        left = binary_string(n-1, st + "0")
        right = binary_string(n-1, st + "1")
        return left + right
        



def get_binary_strings(n):
    """
    Args:
     n(int32)
    Returns:
     list_str
    """
    # Write your code here.
    return binary_string(n, "")

print(get_binary_strings(3))