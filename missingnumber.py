n=int(input())
a = list(map(int.input().split()))
sum1=0
sum2=0
for i in range(1,n+1):
    sum1=sum+i
    for i in range(n-1):
        sum2+=a[i]
        print(sum1-sum2)