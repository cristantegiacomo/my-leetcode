class Solution {
public:
    long long minimumCost(string source, string target, vector<char>& original, vector<char>& changed, vector<int>& cost) 
    {
        const int INF = 1e9;
        int n = ssize(source), m = ssize(original);

        // floyd warshall
        vector<vector<int>> dist(26, vector<int>(26, INF));  // distanza tra tutte le lettere
        for (int i = 0; i < 26; i++) dist[i][i] = 0;
        for (int i = 0; i < m; i++)
        {
            int a = original[i] - 'a';
            int b = changed[i] - 'a';
            dist[a][b] = min(dist[a][b], cost[i]);
        }

        for (int k = 0; k < 26; k++)
            for (int i = 0; i < 26; i++)
                for (int j = 0; j < 26; j++)
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j]);

        long long res = 0;
        for (int i = 0; i < n; i++)
        {
            int a = source[i] - 'a';
            int b = target[i] - 'a';
            if (dist[a][b] == INF) return -1;
            else res += dist[a][b];
        }

        return res;     
    }
};