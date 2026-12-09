def binary_search_index(nums, target):
    """Return the index of target in the sorted list nums, or -1."""
    # This is correct but reads every value. The big tests allow only a few reads.
    left = 0
    right = len(nums) - 1
    while left <= right :
        mid = (left + right)//2
        if nums[mid] > target :
            right = mid - 1
        elif nums[mid] < target :
            left = mid + 1
        else :
            return mid
    return -1
