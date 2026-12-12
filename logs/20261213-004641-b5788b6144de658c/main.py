ds=list(map(int, input().split()))
k=int(input())
n=len(ds)
kq=[]
for i in range(n):
  for j in range(i+1,n):
    if ds[i] + ds[j] == k:
      tap_pen=(ds[i], ds[j])
      if tap_pen not in kq:
        kq.append(tap_pen)
print(sorted(kq))
      