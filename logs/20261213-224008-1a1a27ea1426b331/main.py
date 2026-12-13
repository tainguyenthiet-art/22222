ds=list(input().split())
kq={}

for i in ds:
  if i in kq:
    kq[i]+=1
  elif i not in kq:
    kq[i]=1
print(kq)