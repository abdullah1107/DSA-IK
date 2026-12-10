def helper(arr, index, prefix, results):

    if len(arr) == 0:
        results.add(tuple(prefix))
        return


    if index == len(arr):
        return



    remaining = arr[ :index] + arr[index+1: ]


    helper(remaining, 0, prefix+[arr[index]], results)


    helper(arr, index+1, prefix, results)



def test(arr):
    results = set()
    helper(arr, 0, [], results)
    return [list(item) for item in sorted(results)]


print(test([1,2,2]))