def hamming_distance(x: int, y: int) -> int:
  kc=0
  if x==y:
    return 0
  while x//2!=0 or y//2!=0:
    if x%2!=y%2:
      kc+=1
    x//=2
    y//=2
  return kc+1  

x, y = map(int, input().split())
print(hamming_distance(x, y))