ds=input().split()
a=len(ds)
k=int(input())
kq={}
for i in range(0,a,2):
  keys=ds[i]
  value=int(ds[i + 1])
  if value > k:
    kq[keys]=value
print(kq)
  