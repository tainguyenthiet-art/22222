n=tuple(map(int, input().split()))
k=int(input())
a=len(n)
if a > 0:
  k=k % a
  c=n[k:] + n[:k]
  
print(c)