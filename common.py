n=int(input())
a=set(map(int,input().split()))
b=set(map(int,input().split()))
c=a.intersection(b)
if not c:
    print("NO common values")
else:
    print(*c)