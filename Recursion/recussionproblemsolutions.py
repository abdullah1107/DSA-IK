# Print N to 1
def print_n_to_1(n):
    if n == 0:
        return
    print(n)
    print_n_to_1(n-1)

#print_n_to_1(5)


#Print 1 to N

def one_to_N(n, index):
    if index == n+1:
        return
    print(index)

    one_to_N(n, index+1)

#one_to_N(10, 1)

def print_numbers(n):

    if n == 0:
        return

    print_numbers(n - 1)

    print(n)


#print_numbers(5)

################## Factorial ##########################
# n! = n (n-1) (n-2) ......2*1
def factorial(n):
    if n == 1:
        return 1
    
    return n*factorial(n-1)

#print(factorial(3))
#####################Sum of N number##############
def sum_of_N_number(n):
    if n == 1:
        return 1
    return n+sum_of_N_number(n-1)

#print(sum_of_N_number(10))

# print inside method
def sum_of_n_integer(n, total, index):
    if index == n+1:
        print(total)
        return
    sum_of_n_integer(n, total+index, index+1)

# sum_of_n_integer(5, 0, 1)

def sum_of_n_integer1(n, total):
    if n == 0:
        print(total)
        return
    sum_of_n_integer1(n-1, total+n)

#sum_of_n_integer(5, 0)

####### array element sum ####################

def sum_of_array_elements(array, index, sum):
    if index == len(array):
        print(sum)
        return
    sum = sum + array[index]
    sum_of_array_elements(array, index+1, sum)

#sum_of_array_elements([1,2,3,4,5,6], 0, 0)

############# String reverse ##################
def reverse_string(st, index):
    if index < 0:
        return
    print(st[index])
    
    reverse_string(st, index-1)

#reverse_string("mamun", len("mamun")-1)

################### Check Palindrome ##############

def check_palindrome(st, left, right):
    if left == right:
        return True
    if st[left] != st[right]:
        return False
    return check_palindrome(st, left+1, right-1)

#print(check_palindrome("MADAM", 0, len("MADAM")-1))

def fibonacci(n):
    if n == 0 or n == 1 or n == 2:
        return 1
    return fibonacci(n-1) + fibonacci(n-2)


print(fibonacci(5))


