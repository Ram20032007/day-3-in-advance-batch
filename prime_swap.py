def is_prime(n):
    if n<2:
        return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            return 0
    return 1

l=list(map(int,input().split()))
j=len(l)-1
for i in range(len(l)//2):
    if is_prime(l[i])==0 and is_prime(l[j])==1:
        l[i],l[j]=l[j],l[i]
        i+=1
        j-=1
    
    if is_prime(l[i])==1:
        i+=1
    if is_prime(l[j])==1:
        j-=1
print(l)