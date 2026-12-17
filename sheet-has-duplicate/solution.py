def has_duplicate(nums):
    """Return True if any value appears at least twice."""
    # This is correct but too slow: it compares every pair of values.\
    visited = set()
    for i in range(len(nums)):
        if nums[i] in visited :
            return True
        visited.add(nums[i])
    return False
