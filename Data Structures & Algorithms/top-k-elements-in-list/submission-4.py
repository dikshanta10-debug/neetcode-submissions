class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Step 1: count how many times each number appears.
    # [1,1,1,2,2,3] -> {1: 3, 2: 2, 3: 1}
        d = {}
        for x in nums:
            d[x] = d.get(x, 0) + 1

    # Step 2: sort the numbers (the keys of d) by their count, highest first.
    # key=d.get means "sort each number by d[number]", i.e. its count.
    # {1: 3, 2: 2, 3: 1} -> [1, 2, 3]
        nums_sorted = sorted(d, key=d.get, reverse=True)

    # Step 3: take the first k numbers, which are the k most frequent.
    # [1, 2, 3][:2] -> [1, 2]
        return nums_sorted[:k]