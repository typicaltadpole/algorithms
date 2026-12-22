def twoSum(self, nums: list[int], target: int) -> list[int]:
    for i in range(len(nums)):
        num = nums[i]
        num_to_idx_map[num] = i
    
    for i in range(len(nums)):
        num = nums[i]
        complement = target - num
        if complement in num_to_idx_map:
            idx = num_to_idx_map[complement]
            if idx == i:
                continue
            return [i, idx]

    return []
    