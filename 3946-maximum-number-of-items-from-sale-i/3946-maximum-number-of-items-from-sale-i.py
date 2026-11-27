class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        bonus = [0] * n

        for i in range(n):
            factor_i = items[i][0]
            for j in range(n):
                factor_j = items[j][0]
                if i != j and factor_j % factor_i == 0:
                    bonus[i] += 1

        
        dp = [0] * (budget + 1)

        for i in range(n):
            price = items[i][1]
            free_copies = bonus[i]

            if price <= budget:
                # Primo acquisto, (0/1 Knapsack sinistra <-- destra)
                for b in range(budget, price - 1, -1):
                    dp[b] = max(dp[b], dp[b - price] + 1 + free_copies) #dp[b - price]: copie che avrei se non avessi acquistato questo pezzo, devo aggiornare tutte quelle future (cosi da non crearsi buchi del tipo dp=[0,0,10,0,0] e dp[budget] contiene sempre il maggiore numero di copie)
                # Secondo acquisto, (Unbounded Knapsack sinistra --> destra)
                for b in range(price, budget + 1):
                    dp[b] = max(dp[b], dp[b - price] + 1)

        return dp[budget]