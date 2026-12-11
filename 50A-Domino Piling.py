401666880	
401667269
area_pieces = 2
n = 1
for i in range(n):
  board  = input().split()
   
  area = int(board[0])*int(board[1])
  if area % 2 == 0:
    print(int(area/area_pieces))
 
  else:
    print(int((area-1) / area_pieces))

Simplified

n,m= map(int,input().split())
area = (n*m)//2
print(area)
