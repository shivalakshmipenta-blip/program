n=int(input())
q=list(map(int,input().split()))
for i in range(n-1):
    if a[i]>a[i+1]:
        print(a[i],end=" ")
print(a(n-1))
