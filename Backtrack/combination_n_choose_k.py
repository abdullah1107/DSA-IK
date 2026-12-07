def print_data(dataAraay):

    selected = []

    for i in range(len(dataAraay)):
        if dataAraay[i] == 1:
            selected.append(i+1)
    print(selected)
    





def backtrack_1_0(arr, index, n, k):
    if index == n:
        if k == 0:
            print_data(arr)
        return 

    #exclude
    arr[index] = 0
    backtrack_1_0(arr, index+1, n, k)

    #include
    arr[index] = 1
    backtrack_1_0(arr, index+1, n, k-1)




    
print(backtrack_1_0([0] * 4, 0, 4, 2))



#print(combination_n_choose_k(4))
