401649789
401650398

n = int(input())
 
for i in range(n):
  word = input()
 
  length = int(len(word))
  if length >10:
    print(str(word[0]) + str(length-2) + str(word[-1]))
 
  else:
    print(word)
