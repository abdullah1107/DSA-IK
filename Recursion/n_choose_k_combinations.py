# Input: n = 4, k = 2

# Out: [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]

def n_choose_k(array, n, k, index, results):
    if index == n:
        if k == 0:
            temp = []
            for i in range(len(array)):
                if array[i] == 1:
                    temp.append(i+1)
            results.append(temp)
        return

    array[index] = 0
    n_choose_k(array, n, k, index+1, results)

    array[index] = 1
    n_choose_k(array, n, k-1, index+1, results)



n = 4
k = 2
array = [0]*n
results = []
n_choose_k(array, n, k, 0, results)
print(results)
