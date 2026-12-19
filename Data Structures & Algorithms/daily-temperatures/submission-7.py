class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # num of days till warmer than i day
        # compare ith day temp and remember index i
        # at curr update idx - i if curr temp is higher than top of stack (cont till colder)
        n = len(temperatures)
        res = [0] * n
        st = [] # (t, i)
        for i, t in enumerate(temperatures):
            while st and st[-1][0] < t:
                _, idx = st.pop()
                res[idx] = i - idx
            st.append((t, i))
        return res
        