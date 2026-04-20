class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # We have to either step at floor 1 or floor 0, min value at n will be 
        # min of cost of n-2 + result value at n-2 and cost of n-1 + result value of n-1
        results = [0, 0]
        for i in range(2,len(cost)+1):
            results.append(min(cost[i-2]+results[i-2], cost[i-1]+results[i-1]))
        # print(results)
        return results[-1]

        