'''
DSATopic & Problem Title: DSA — Strings: Valid Palindrome (Alphanumeric Only)Problem Description: Given a string s, return True if it reads the same forward and backward after converting all uppercase letters to lowercase and removing all non-alphanumeric characters. Constraints: $1 \le |s| \le 2 \times 10^5$.Sample Input: "A man, a plan, a canal: Panama" → Output: TrueSample Input: "race a car" → Output: FalseConcepts You Will Learn:Filtering noise characters cleanly when evaluating string symmetry.Comparing $O(n)$ space string-building vs. $O(1)$ space in-place checking.Concepts You Must Implement:Character classification (str.isalnum()), case folding (.lower()), string normalization or index comparison, empty/punctuation-only edge case handling.
'''

def is_palindrome(s):
    s=s.lower()
    i = 0
    j = len(s)-1

    while i < j:
        if not s[i].isalnum():
            i += 1
        elif not s[j].isalnum():
            j -= 1
        else :
            if s[i] != s[j]:
                return False
            i += 1
            j -= 1
    return True

print(is_palindrome("A man, a plan, a canal: Panama"))