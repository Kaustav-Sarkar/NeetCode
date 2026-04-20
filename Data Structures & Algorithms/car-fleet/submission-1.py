class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = []
        for i in range(len(position)):
            pairs.append((position[i], speed[i]))
        pairs.sort()
        values = [(target-pairs[i][0])/pairs[i][1] for i in range(len(pairs))]
        res = []
        for i in range(len(values)):
            while len(res)>0 and res[-1]<= values[i]:
                res.pop()
            res.append(values[i])
        return len(res)