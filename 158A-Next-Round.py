401679275
n,k = map(int,input().split())
scores = list(map(int,input().split()))
k_score = scores[k-1]
a = 0
for i in range(n):
  if scores[i]>=k_score and scores[i] >0:
    a+=1
 
  else:
    continue
 
print(a)
