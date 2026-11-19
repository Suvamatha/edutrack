nums = (1,4,9, 16, 25, 36, 49, 64, 81, 100)
idx = 0
x= 64

while idx < len(nums):
    if (nums[idx] == x):
        print("found at: ",idx)
    else:
        print("Finding...")
    idx += 1