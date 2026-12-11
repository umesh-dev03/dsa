class Solution:
    def convert(self, s: str, numRows: int) -> str:

        if numRows == 1:
            return s

        res = [""] * numRows

        i = 0
        upd = 1

        for c in s:
            res[i] += c

            if i == 0:
                upd = 1
            elif i == numRows - 1:
                upd = -1

            i += upd

        return "".join(res)