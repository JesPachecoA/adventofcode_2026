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

d=dd(int)
v=[]
for line in sys.stdin:
  x=int(line)
  if x==-1:
    break
  d[x]+=1
for key,item in d.items():
  v.append((item,key))
sol=1
v.sort()#Same code as 1_1, just remove the reverse=True here
for i in range(3):
  sol*=v[i][1]
print(sol)