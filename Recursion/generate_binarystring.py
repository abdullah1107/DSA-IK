# Given an integer n, generate all possible binary strings of length n containing only 0 and 1
# n = 3
# ["000", "001", "010", "011", "100", "101", "110", "111"]

def generate_binary_string(n, prefix, results):
    
    if n == 0:
        #print(prefix)
        results.append(prefix)
        return

    #stringArray[index] = '0'
    generate_binary_string(n-1, prefix + "0", results)

    #stringArray[index] = '1'
    generate_binary_string(n-1, prefix + "1", results)


# print(generate_binary_string(3, "", []))

def buildFunction():
    results = []
    generate_binary_string(3, "", results)
    return results

print(buildFunction())



# def generate_binary(n, index, binary, results):

#     if index == n:
#         results.append("".join(binary))
#         return

#     binary[index] = "0"
#     generate_binary(n, index + 1, binary, results)

#     binary[index] = "1"
#     generate_binary(n, index + 1, binary, results)


# n = 3
# results = []
# binary = ["0"] * n

# generate_binary(n, 0, binary, results)

# print(results)
    

