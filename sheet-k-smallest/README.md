# K Smallest Numbers

Beginner | dsa-sheet | basics | python-toolbox

Return the `k` smallest numbers of `nums` in increasing order. If `k` is larger than the list, return all of them sorted. Equal values count separately.

### Examples

**Example 1**

Input:

```python
k_smallest([7, 2, 9, 4, 2], 3)
```

Output:

```text
[2, 2, 4]
```

**Example 2**

Input:

```python
k_smallest([5, 1], 10)
```

Output:

```text
[1, 5]
```

### Constraints

- `0 <= len(nums) <= 3 * 10**5`
- `0 <= k <= 3 * 10**5`
- `-10**9 <= nums[i] <= 10**9`
