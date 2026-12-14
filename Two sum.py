# Solution 1
class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i] +nums[j] == target:
                    return [i,j]


# Solution 2
class Solution(object):
    def twoSum(self, nums, target):
        arr = [(num,i) for i,num in enumerate(nums)]
        arr.sort()
        left = 0
        right = len(arr) - 1
        while left < right:
            total = arr[left][0] + arr[right][0]
            if total == target:
                return [arr[left][1],arr[right][1]]
            elif total < target:
                left += 1
            else : 
                right -= 1

# Solution 3
class Solution(object):
    def twoSum(self, nums, target):
        seen = {}
        for i in range(len(nums)):
            required = target - nums[i]
            if required in seen:
                return [seen[required],i]
            seen[nums[i]]=i
        
               
