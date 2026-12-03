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

v=[]
for line in sys.stdin:
  line=line.strip()
  if len(line)<2:
    break
  aux=[True if c=='#' else False for c in line]
  v.append(aux)
sol=0
#im adding one loop, ik the complexity is now O(n^4), but input is so small its fine
#the idea is to recreate the squares from their upper right side (or the closest to that description)
#this avoids counting each square more than once, as only one side of each square will fit that description
for i in range(len(v)):
  for j in range(len(v[0])):
    if not v[i][j]:continue
    for ii in range(i,len(v)):
      for jj in range(j+1,len(v[0])):
        if not v[ii][jj]:continue
        x=j-jj
        y=ii-i
        #yes, more lazy checking to make sure coords are inside bounds
        if i+x<0:continue
        if jj+y>=len(v[0]):continue
        if v[i+x][j+y] and v[ii+x][jj+y]:
          sol+=1
print(sol)
#very fun problem (code can probably be optimized, but a star is a star :P)