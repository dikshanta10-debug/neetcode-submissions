class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}                     # create the dictionary first
        for x in nums:             # loop over the original values (no set, no sorting)
            d[x] = d.get(x, 0) + 1 # update the count and save it
        
        pairs = sorted(d.items(), key=lambda pair: pair[1], reverse=True)

    # Step 3: take the first k pairs and keep only the number from each.
    # pairs[:k] -> the first k pairs, e.g. k=2: [(1, 3), (2, 2)]
    # pair[0]   -> the number part of each pair
        result = []
        for pair in pairs[:k]:
            result.append(pair[0])

        return result      # [1, 2]