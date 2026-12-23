class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_dict = {}
        for c in t:
            t_dict[c] = t_dict.get(c, 0) + 1
        left = right = 0
        min_length = float('inf')
        min_left, min_right = -1, -1
        found_len = 0
        while right < len(s):
            right_char = s[right]
            if right_char in t_dict:
                t_dict[right_char] -= 1
                if t_dict[right_char] >= 0:
                    found_len += 1
            while left <= right and (s[left] not in t_dict or t_dict[s[left]] < 0):
                left_char = s[left]
                if left_char in t_dict:
                    t_dict[left_char] += 1
                left += 1
            if found_len == len(t):
                length = right - left + 1
                if length < min_length:
                    min_length = length
                    min_left, min_right = left, right
            right += 1
        return s[min_left:min_right + 1] if min_left != -1 else ''
