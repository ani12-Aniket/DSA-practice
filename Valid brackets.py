
class Solution:
    def isValid(self, s):
        stack = []

        pairs = {
            ')': '(',
            '}': '{',
            ']': '['
        }

        for char in s:
            if char in pairs:
                if not stack or stack[-1] != pairs[char]:
                    return False
                stack.pop()
            else:
                stack.append(char)

        return len(stack) == 0


# Main program
s = input("Enter parentheses: ")

solution = Solution()
result = solution.isValid(s)

if result:
    print("[+] Done")
else:
    print("[-] Wrong")
