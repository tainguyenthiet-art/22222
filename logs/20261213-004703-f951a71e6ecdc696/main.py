ds=list(input().split())
a=len(ds)
d1={}
for i in range(0,a,2):
  keys=ds[i]

  value=ds[i + 1]
  d1[value]=keys
print(d1)
    
    
