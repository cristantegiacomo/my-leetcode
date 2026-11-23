class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        mp = defaultdict(list)
        res = [-1.0] * len(queries)
        for i, eq in enumerate(equations):
            x, y = eq
            mp[x].append((y, values[i]))
            mp[y].append((x, 1 / values[i]))
        #for n in mp: mp[n].append((n, 1.0))


        for i, qr in enumerate(queries):
            numq, denq = qr

            q = deque([(numq, 1.0)]) # (num, weight)
            visit = set()

            if numq not in mp or denq not in mp:
                continue

            while q:
                n, w = q.popleft()
                if n == denq:
                    res[i] = w
                for num, weight in mp[n]:
                    if num not in visit:
                        visit.add(num)
                        q.append((num,w * weight))
                        
        return res