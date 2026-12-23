class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == '':
            return ''
        
        left_i = right_i = -1
        min_len = float('inf')

        t_dict = {}
        for c in t:
            t_dict[c] = t_dict.get(c, 0) + 1
        s_dict = {}
        found_unique = 0

        left = 0
        for right in range(len(s)):
            right_char = s[right]
            s_dict[right_char] = s_dict.get(right_char, 0) + 1
            if right_char in t_dict and s_dict[right_char] == t_dict[right_char]:
                found_unique += 1
            
            while found_unique == len(t_dict):
                curr_len = right - left + 1
                if curr_len < min_len:
                    min_len = curr_len
                    left_i, right_i = left, right
                
                left_char = s[left]
                s_dict[left_char] -= 1
                if left_char in t_dict and s_dict[left_char] < t_dict[left_char]:
                    found_unique -= 1
                left += 1
        return '' if min_len == float('inf') else s[left_i:right_i + 1]