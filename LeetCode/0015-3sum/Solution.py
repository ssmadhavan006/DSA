class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        answer = []
        if n<3:
            return answer

        nums.sort()

        for fixed in range(n-2):
            if fixed>0 and nums[fixed] == nums[fixed-1]:
                continue

            left=fixed+1
            right=n-1

            while left<right:
                current_sum = (nums[fixed]+nums[left]+nums[right])

                if current_sum<0:
                    left+=1
                elif current_sum>0:
                    right-=1
                else:
                    answer.append([nums[fixed],nums[left],nums[right]])
                    left+=1
                    right-=1

                    while(left<right and nums[left] == nums[left-1]):
                        left+=1
                    while(left<right and nums[right]==nums[right+1]):
                        right-=1
        return answer    