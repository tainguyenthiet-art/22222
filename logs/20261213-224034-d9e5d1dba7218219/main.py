a=list(map(int, input().split()))
b=list(map(int, input().split()))
x=b.copy()
kq=[]
for i in a:
    
    if i in x and i not in kq:
      kq.append(i)
print(kq)