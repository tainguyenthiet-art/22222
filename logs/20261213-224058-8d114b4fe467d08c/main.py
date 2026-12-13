n=map(int, input().split())
a=list(n)
b=len(a)
is_prime=int(max(a))
for i in range(0,b):
  is_tang=all(a[i] < a[i + 1])
  is_giam=all(a[i] > a[i + 1])
if is_tang:
  print('Tang')