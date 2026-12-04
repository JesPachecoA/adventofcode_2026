import sys
from math import * # use ** or pow
from builtins import pow
from collections import deque, Counter, defaultdict as dd
from heapq import *
from bisect import *
from cmath import *

sys.setrecursionlimit(10**5)
buf,drint = sys.stdin.buffer, lambda *args, **kwargs: None
# buf= open("in.in", "rb") # debug input
drint=print # debug output

def input():
  bytes = buf.readline()
  if bytes: return bytes.decode().strip()
  else: exit() #raise EOFError()
def readi(): return int(input())
def readl(): return [int(a) for a in input().split()]
def reads(): return [str(a) for a in input().split()]

#i will first try the easy approach of just putting it all together
#even tho ill probably run into time limit
sol=0
s=[]
for line in sys.stdin:
  if len(line)<2:
    break
  line=line.strip()
  for c in line:
     s.append(c)
print(len(s))
#20K length isnt that bad, since this algorithm has O(n^2) complexity, thats 4*10^8, which is honestly not that bad, this might actually work

#its basically the same but for only one case, only optimization was done was how the temp vector is declared
#declaring and constructing it like in part 1 is a heavy skill issue tbh xd
for i in range(len(s)):
    temp=['?' for _ in range(i+1)]
    valid=True
    for j in range(len(s)):
        k=j%(i+1)
        if s[j]=='?':continue
        if temp[k]=='?':
            temp[k]=s[j]
        elif temp[k]!=s[j]:
           valid=False
           break
    if valid:
       sol=i+1
       break
print(sol)