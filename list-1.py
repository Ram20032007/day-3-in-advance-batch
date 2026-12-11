l=list(map(int,input().split()))
j=len(l)-1
for i in range(len(l)):
    if l[i]%2==0 and l[j]%2!=0:
        l[i],l[j]=l[j],l[i]
        j-=1
        i+=1
    elif l[i]%2==0:
        j-=1
    elif l[j]%2!=0:
        i+=1
print(l)