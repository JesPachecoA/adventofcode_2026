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

#we will simply modify this function by doing a few things
#first, we will remove depth, and change the condition to be len(s)<=4
#secondly, to avoid falling into an infinite loop, we'll simply return if s is already in our set
def recursion(s):
  global st, instructions
  if s in st or len(s)>4:
    return
  st.add(s)
  for ins in instructions:
    if len(ins)==1:
      if s=='0':recursion(ins[0])
      else:recursion(s+ins[0])
    elif ins[0]=='*':
      recursion(str(int(s)*int(ins[1])))
    elif ins[0]=='/':
      recursion(str(int(s)//int(ins[1])))
    elif ins=='bksp':
      if len(s)==1:recursion('0')
      else:recursion(s[:-1])
    elif ins=='oct':
      recursion(str(oct(int(s)))[2:])
    else:
      recursion(s.replace(ins[0], ins[3]))
  return
  

st=set()
instructions=reads()
for i in range(len(instructions)):
  instructions[i]=instructions[i][1:-1]
recursion('0')
sol=0
for s in st:
  sol+=int(s)
print(sol)

#i really enjoyed this problem, the first part being this useful in the second felt incredibly rewarding :)