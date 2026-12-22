class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_dict = {}
        for c in t:
            t_dict[c] = t_dict.get(c, 0) + 1
        left = right = 0
        min_length = float('inf')
        min_res = ''

        left = right = -1
        for i in range(len(s)):
            if s[i] in t_dict:
                left = right = i
                break
        if left == -1:
            return ''
        found_char = 0
        while right < len(s):
            right_char = s[right]
            if right_char in t_dict:
                t_dict[right_char] -= 1
                if t_dict[right_char] >= 0:
                    found_char += 1
                if found_char == len(t):
                    if right - left + 1 < min_length:
                        min_length = right - left + 1
                        min_res = s[left:right+1]
            left_char = s[left]
            if t_dict[left_char] < 0:
                while s[left] not in t_dict or t_dict[s[left]] < 0 and left <= right:
                    left_char = s[left]
                    if left_char in t_dict:
                        t_dict[left_char] += 1
                    left += 1
                if found_char == len(t):
                    if right - left + 1 < min_length:
                        min_length = right - left + 1
                        min_res = s[left:right + 1]
            right += 1
        return min_res

