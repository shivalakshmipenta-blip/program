n=int(input())
m=int(input())
a=list(map(int,input().split()))
b=list(map(int,input().split()))
a.extend(b)
count=0
for i in a:
  if i%2==0:                     
    count +=1
print(count)