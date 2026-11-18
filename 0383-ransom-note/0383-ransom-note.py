class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        countsRansom = Counter(ransomNote)
        countsMagazine = Counter(magazine)

        for c in countsRansom:
            if countsMagazine[c] < countsRansom[c]:
                return False
        return True