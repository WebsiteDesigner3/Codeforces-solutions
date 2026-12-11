401657710

n = int(input())
a = 0
for i in range(n):
  userlist = input().split()
  if userlist.count("1")>=2:
    a+=1
  else:
    continue
 
print(a)
