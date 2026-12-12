class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # map array of alpha list: answer list
        res = defaultdict(list)
        def sortedChar(s):
            return "".join(sorted(s))
        
        for s in strs:
            arr = sortedChar(s)
            res[arr].append(s)
        return list(res.values())