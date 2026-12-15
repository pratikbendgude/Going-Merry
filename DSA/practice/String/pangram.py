#!/usr/bin/env python3


from string import ascii_lowercase

def checkPangram(s):

    # Check every lowercase letter
    for ch in ascii_lowercase:
        found = False

        # Search for the current letter in the string
        for i in range(len(s)):
            if ch == s[i].lower():
                found = True
                break

        # If any letter is missing, it is not a pangram
        if not found:
            return False

    # All letters are present
    return True

if __name__ == "__main__":
    s = "The quick brown fox jumps over the lazy dog"

    if checkPangram(s):
        print("true")
    else:
        print("false")



def checkPangram(s):

    # Mark the letters present in the string
    vis = [False] * 26

    for c in s:

        # Mark uppercase letters
        if 'A' <= c <= 'Z':
            vis[ord(c) - ord('A')] = True

        # Mark lowercase letters
        elif 'a' <= c <= 'z':
            vis[ord(c) - ord('a')] = True

    # Check if all letters are present
    return all(vis)


if __name__ == "__main__":
    s = "The quick brown fox jumps over the lazy dog"
    print("true" if checkPangram(s) else "false")