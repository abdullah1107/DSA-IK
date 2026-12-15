      
        #         ""
        #       /    \
        #      a      A
        #      |      |
        #     a1      A1
        #    /  \    /  \
        #  a1z a1Z  A1z A1Z

def helper(s, prefix, index, results):

    if index == len(s):
        results.append(prefix)
        return

    if s[index].isdigit():
        helper(s, prefix + s[index], index + 1, results)

    else:
        helper(s, prefix + s[index].lower(), index + 1, results)

        helper(s, prefix + s[index].upper(), index + 1, results)



def letter_case_permutations(s):
    results = []
    helper(s, "", 0, results)
    return results



print(letter_case_permutations("a1z"))