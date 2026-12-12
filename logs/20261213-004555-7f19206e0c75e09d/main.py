n=input().split()
kq={}
for item in n:
  k, v = item.split(':', 1)
  if k not in kq:
    kq[k]=[]
  kq[k].append(v)
print(kq)`