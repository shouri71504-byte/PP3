def move_zeros(nums):
    pos = 0
    for num in nums:
        if num != 0:
            nums[pos] = num
            pos += 1
    while pos < len(nums):
        nums[pos] = 0
        pos += 1
    return nums
numbers = [ int(x) for x in input("Enter the numbers separated by space:").split()]
print("Original:", numbers)
print("Modified:", move_zeros(numbers))
