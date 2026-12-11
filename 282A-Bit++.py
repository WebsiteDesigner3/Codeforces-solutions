401660116

n = int(input())
x = 0
for i in range(n):
  x_value = input()
  if x_value.count("+")==2 :
    x+=1
 
  else:
    x-=1
 
print(x)
