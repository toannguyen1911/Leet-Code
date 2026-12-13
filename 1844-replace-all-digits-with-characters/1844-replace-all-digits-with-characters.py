class Solution:
    def replaceDigits(self, s: str) -> str:
        """
            Time: O(n)
            Space: O(n)
        """
        res = "";
        n = len(s);

        for i in range(n):
            c = s[i];
            if i %2 != 0:
                print(s[i -1], c);
                c = chr(ord(s[i -1]) + int(c));
            res += c;

        return res;
