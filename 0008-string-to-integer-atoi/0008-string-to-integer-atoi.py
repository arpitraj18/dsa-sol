class Solution:
    def myAtoi(self, s: str) -> int:
        n = len(s)
        i = 0

        # 1. Skip leading whitespace
        while i < n and s[i] == " ":
            i += 1

        if i == n:
            return 0

        # 2. Determine sign
        sign = 1
        if s[i] in ("+", "-"):
            if s[i] == "-":
                sign = -1
            i += 1

        # 3. Convert digits and handle 32-bit clamping
        INT_MAX = (1 << 31) - 1  #  2147483647
        INT_MIN = -(1 << 31)      # -2147483648
        pos_limit = INT_MAX // 10           # 214748364
        neg_limit = abs(INT_MIN) // 10      # 214748364
        num = 0

        while i < n and "0" <= s[i] <= "9":
            digit = ord(s[i]) - ord("0")

            if sign == 1 and (num > pos_limit or (num == pos_limit and digit > 7)):
                return INT_MAX
            if sign == -1 and (num > neg_limit or (num == neg_limit and digit > 8)):
                return INT_MIN

            num = num * 10 + digit
            i += 1

        return sign * num