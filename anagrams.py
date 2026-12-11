s1=input("Enter 1st string: ")
s2=input("Enter 2nd string: ")
d={}
for i in s1:
    d[i]=d.get(i,0)+1
for i in s2:
    d[i]=d.get(i,0)-1
f=0
for i in d.values():
    if i!=0:
        f=0
    else:
        f=1
if f==0:
    print("Not anagrams!")
else:
    print("anagrams!")