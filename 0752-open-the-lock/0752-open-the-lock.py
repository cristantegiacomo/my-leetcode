class Solution:
    def openLock(self, deadends: list[str], target: str) -> int:
        
        def getChildren(lock):
            res = []
            for i, c in enumerate(lock):
                nxt_dig = str((int(c) + 1) % 10)
                res.append(lock[:i] + nxt_dig + lock[i+1:])
                prev_dig =str((int(c) - 1 + 10) % 10)
                res.append(lock[:i] + prev_dig + lock[i+1:])
            return res


        q = deque([("0000", 0)])  # (lock, moves)
        visit = set(deadends)
        if "0000" in visit: # se 0000 in deadends
            return -1
        visit.add("0000")

        while q:
            lock, moves = q.popleft()
            if lock == target:
                return moves

            for child in getChildren(lock):
                if child not in visit:
                    visit.add(child)
                    q.append((child, moves + 1))

        return -1