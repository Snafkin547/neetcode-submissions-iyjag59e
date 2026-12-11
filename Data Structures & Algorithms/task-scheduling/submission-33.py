class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # Fastest Approach: Not leaving same char at the end
        # prioritize majority
        # memorize the ealiest cycle
        # if within the cycle, execute the majority
        # if no un-executed task in the pipeline, jump to the cycle
        
        counts = [-c for c in Counter(tasks).values()]
        heapq.heapify(counts) # -negative counts

        cooldown = [] # next cycle, balance
        cycle = 0

        while counts or cooldown:
            cycle += 1
            
            # P1: cooldown if biggest
            if cooldown and cooldown[0][0] <= cycle and (not counts or - counts[0] < cooldown[0][1]):
                time, balance = heapq.heappop(cooldown)
                if balance > 1:
                    heapq.heappush(cooldown, (cycle + n + 1, balance - 1))
                

            # P2: new tasks in counts
            elif counts:
                neg_balance = heapq.heappop(counts)
                if neg_balance < -1:
                    heapq.heappush(cooldown, (cycle + n + 1, - neg_balance - 1))


            # P3: jump to next available cycle
            else:
                time, balance = heapq.heappop(cooldown)
                cycle = time
                if balance > 1:
                    heapq.heappush(cooldown, (cycle + n + 1, balance - 1))

        return cycle