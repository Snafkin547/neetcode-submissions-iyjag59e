class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # map array of alpha list: answer list
        res = defaultdict(list)
        def alphalist(s):
            arr = [0] * 26
            for c in s:
                arr[ord(c) - ord('a')] += 1
            return "#".join([str(i) for i in arr])
        
        for s in strs:
            arr = alphalist(s)
            res[arr].append(s)
        return list(res.values())