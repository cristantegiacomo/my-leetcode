// soluzione 2 
using ll = long long;
class Solution {
public:
    int numTilings(int n)
    {
        if (n == 1) return 1;
        constexpr int MOD = 1'000'000'007;
        vector<ll> F(n + 1), P(n + 1);
        F[1] = 1; P[1] = 0; // i = 1
        F[2] = 2; P[2] = 1; // i = 2

        for (int i = 3; i <= n; i++)
        {
            F[i] = (F[i - 1] + F[i - 2] + 2 * P[i - 1]) % MOD;
            P[i] = (F[i - 2] + P[i - 1]) % MOD;
        }
    
        return F[n];
    }
};
// stato 1: FULL (al blocco i quanti modi ci sono per coprire tutto il blocco)
// stato 2: PARTIAL (al blocco i quanto modi ci sono per coprire il blocco parzialmente)