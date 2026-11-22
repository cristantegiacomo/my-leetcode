class Solution:
    def snakesAndLadders(self, board: list[list[int]]) -> int:
        
        n = len(board)
        mp = {}
        r, c = n - 1, 0 
        curr = 1

        for i in range(1,n**2+1):
            mp[i] = (r,c)
            if (n-1 - r) %2 == 0:   # verso dx
                if c != n - 1:
                    c += 1
                else:
                    r -= 1
            else:
                if c != 0:
                    c -= 1
                else:
                    r -= 1

        q = deque()    # (pos, moves)
        q.append((curr, 0))
        seen = set([curr])

        while q:
            curr, moves = q.popleft()

            for i in range(1,7):
                nxt = curr + i
                if nxt > n **2:
                    break
                r, c = mp[nxt]
                if board[r][c] != -1:
                    nxt = board[r][c]

                if nxt == n **2:
                    return moves + 1
                
                if nxt not in seen:
                    seen.add(nxt)
                    q.append((nxt, moves + 1))
        
        return -1

