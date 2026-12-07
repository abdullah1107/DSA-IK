def fixed_window_template(nums, k):
    n = len(nums)
    
    if n<k:
        return []

    # Step 1: Build the initial window of size k

    window_sum = 0

    for i in range(k):
        window_sum += nums[i]


    # Process the first window
    max_sum = window_sum

    #Step 2: Slide the window from index k to n-1
    for i in range(k, n):
        # Add the new element entering the window
        window_sum += nums[i]

        # Remove the element leaving the window
        window_sum -= nums[i-k]

        # Process the current window
        max_sum = max(max_sum, window_sum)

    return max_sum
    











nums = [2, 1, 5, 1, 3, 2]
k = 3

print(fixed_window_template(nums, k))  # [9]