def sum_scores_by_course(records):
  kq={}
  for k, v in records:
    if k not in kq:
      kq[k]=v
    elif k in kq:
      kq[k]+=v
  return kq
if __name__=="__main__":
  n=int(input())
  records=[]
  for _ in range(n):
    course, score=input().split()
    records.append((course, int(score)))
  ans=sum_scores_by_course(records)
  for course, total in ans.items():
    print(course, total)


  