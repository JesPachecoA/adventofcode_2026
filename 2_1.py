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

pattern='roygbv'
points=input().strip()
prev='r'
sol=0
for c in points:
  #yes, this is a very lazy and poorly optimized way to solve this problem
  x=pattern.find(c)
  y=pattern.find(prev)
  if x<=y:
    x+=6
  sol+=(x-y)
  prev=c
print(sol)