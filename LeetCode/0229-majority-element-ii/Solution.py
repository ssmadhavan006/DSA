class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        candidate1=nums[0]
        candidate2=nums[0]
        count1=0
        count2=0

        for value in nums:
            if value == candidate1:
                count1+=1
            elif value == candidate2:
                count2+=1
            elif count1 == 0:
                candidate1 = value
                count1 = 1
            elif count2 == 0:
                candidate2 = value
                count2 = 1
            else:
                count1-=1
                count2-=1
            
        verified1 = 0
        verified2 = 0

        for value in nums:
            if value == candidate1:
                verified1+=1
            elif value == candidate2:
                verified2+=1
        
        threshold = len(nums)//3
        answer: list[int] = []

        if verified1 > threshold:
            answer.append(candidate1)
        
        if candidate2 != candidate1 and verified2> threshold:
            answer.append(candidate2)
        
        return answer