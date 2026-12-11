s=input()
f=1
for i in range(len(s)):
    if s[i] == s[len(s)-1-i]:
        pass
    else:
        f=0
        break
    if i==len(s)//2:
        break
print("palindrome" if f==1 else "not palindrome")