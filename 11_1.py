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

#part 1 is easy again but im terrified of part 2 xd
acc=2026
for line in sys.stdin:
  if len(line)<2:
    break
  s=line.split()
  x=int(s[2]) if s[2]!='acc' else acc
  y=int(s[4]) if s[4]!='acc' else acc
  if len(s)==9:
    z=int(s[8])
    if s[7]=='<':
      if acc>=z:continue
    else:
      if acc<=z:continue
  if s[3]=='+':
    acc=x+y
  else:
    acc=x-y
print(acc)

#cool and easy warmup problem ^^
#had a lot of work and icpc training today so no part 2 just yet (i think i got an idea on how to solve it tho)