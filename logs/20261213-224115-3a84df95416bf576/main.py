ds=map(int, input().split())
a=list(ds)
b=len(a)
s=0
for i in range(1,b-1):
  if a[i-1] < a[i] and a[i] > a[i+1]:
    s+=a[i]
print(s)
  