import ast
d1= ast.literal_eval(input())
d2= ast.literal_eval(input())
d3=d2.copy()
for i, j in d1.items():
  if i in d3:
    d3[i]+=j
  else:
    d3[i]=j
print(dict(sorted(d3.items())))

