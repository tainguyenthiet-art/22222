n=map(int, input().split())
a=[]
b=[]
for i in n:
  if i % 2 == 0:
    a.append(i)
  else:
    b.append(i)
print(tuple(a))
print(tuple(b))
    