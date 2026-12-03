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
for k in range(len(v)):
  for i in range(len(v[0])):
    for j in range(i+1,len(v[0])):
      l=j-i
      #lazy fix to help prevent indexing ouside the vector (yeah i know it can be done by limiting inside the for loop but this also works :P)
      if k+l>=len(v):
        break
      if v[k][i] and v[k][j] and v[k+l][i] and v[k+l][j]:sol+=1
print(sol)