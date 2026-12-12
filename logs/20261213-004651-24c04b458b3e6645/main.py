ds=list(map(int, input().split()))
kq={}
for i in ds:
  if i in kq:
    kq[i]+=1
  if i not in kq:
    kq[i]=1
ans=[]
is_prime=max(kq.values())
for k, v in kq.items():
  if is_prime == v:
    ans.append(k)
print(min(ans))

  


