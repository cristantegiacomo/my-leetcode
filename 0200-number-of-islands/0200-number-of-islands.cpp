class Solution {
public:
    int numIslands(vector<vector<char>>& grid)
    {
        int rows = ssize(grid), cols = ssize(grid[0]);
        vector<pair<int,int>> directions = {{0,1}, {0,-1}, {1,0}, {-1,0}};

        auto bfs = [&](int r, int c)
        {
            queue<pair<int,int>> q;   // r,c = q.pop()
            q.push({r, c});
            grid[r][c] = '0';

            while (!q.empty())
            {
                auto [r,c] = q.front();
                q.pop();

                for (auto [dr, dc] : directions)
                {
                    int nr = r + dr;
                    int nc = c + dc;
                    if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && grid[nr][nc] == '1')
                    {
                        q.push({nr,nc});
                        grid[nr][nc] = '0';
                    }
                }
            }
        }; // bfs

        int res = 0;
        for (int r = 0; r < rows; r++)
            for (int c = 0; c < cols; c++)
                if (grid[r][c] == '1')
                {                
                    bfs(r,c);
                    res += 1;
                }

        return res;

    } // end
};