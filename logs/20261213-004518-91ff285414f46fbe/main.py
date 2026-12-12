n=list(map(int, input().split()))
kq=[]
for i in n:
  if i not in kq:
    kq.append(i)
print(kq)
