####################################### Binary Problem #######################

def binary_number(array, index, result):
    if index == len(array):
        result.append(array.copy())
        return
    array[index] = 0
    binary_number(array, index+1, result)
    array[index] = 1
    binary_number(array, index+1, result)

def checking_binarynumber(n):
    arr = [0]*n
    res = []

    binary_number(arr, 0, res)

    return res


print(checking_binarynumber(3))

##################################### String Problem #################################
# def binarynumberString(array, n, index, result):
#     if index == len(array):
#         result.append("". join(array))
#         return
#     array[index] = '0'
#     binarynumberString(array, n, index+1, result)

#     array[index] = '1'
#     binarynumberString(array, n, index+ 1, result)
        


# def extra(n):
#     array = [0]*n
#     result = []
#     binarynumberString (array, n, 0, result)

#     print(result)

#print(extra(3))

#######################################################################
    
    