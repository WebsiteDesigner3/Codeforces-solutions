Date : 11-12-2026
First rating : 360
401771636
t = int(input())
 
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
 
    white = []
 
    for x in a:
        if x % 3 != 2:
            white.append(x)
 
    if len(white) > 0:
        print(min(white))
    else:
        print(-1)
