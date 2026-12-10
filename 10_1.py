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


#flood fill and gg i think (with a counter)
def ff(v):
  dq=deque()
  sol=0
  for i in range(len(v)):
    for j in range(len(v[0])):
      if v[i][j]=='S':
        dq=deque()
        dq.append((i,j))
        mx=[0,0,1,-1]
        my=[1,-1,0,0]
        ndq=deque()
        step=1
        while dq:
            x,y=dq.popleft()
            for k in range(4):
                xx=x+mx[k]
                yy=y+my[k]
                if 0<=xx<len(v) and 0<=yy<len(v[0]):
                    if v[xx][yy]=='@':
                        v[xx][yy]='#'
                        sol+=step
                        ndq.append((xx,yy))
                    elif v[xx][yy]=='.':
                        v[xx][yy]='#'
                        ndq.append((xx,yy))
            if not dq:
                dq,ndq=ndq,dq
                step+=1
  return sol


      

prevline='######################'
v=[]
sol=1
for line in sys.stdin:
  if len(line)<2:
    if len(prevline)<2:
      break
    else:
      sol*=ff(v)
      v=[]
  else:
    v.append([c for c in line.strip()])
  prevline=line
print(sol)