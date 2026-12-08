import sys
from math import * # use ** or pow
from builtins import pow
from collections import deque, Counter, defaultdict as dd
from heapq import *
from bisect import *
from cmath import *
#import matplotlib.pyplot as plt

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

#okay i just deleted all my previous code im going insane i swear to god, just read on reddit something that COMPLETELY BREAKS ALL PF MY GRAPH STRUCTURE
#so this part is not toposort, and the previous code is basically useless yay
#even tho i actually found a bug in the solvebetween function, but didnt correct it, just put it as a comment

#so, how can we solve this problem?
#reading through reddit, somebody mentioned gaussian elimination, so thats what im doing
#i mean, i got it in my cp cheatsheet to be used (and im so goddamn tired of this problem)
#and yes im probably coding this in the most horrendous way possible, its 2am and i woke up at 7am, so im drained, but i want the solve on today's date

def gauss_jordan(a):
    n = len(a)
    m = len(a[0])
    row = 0
    for col in range(m - 1):
        sel = row
        for i in range(row, n):
            if abs(a[i][col]) > abs(a[sel][col]):
                sel = i
        if abs(a[sel][col]) < 1e-12:
            continue
        a[row], a[sel] = a[sel], a[row]
        div = a[row][col]
        for j in range(col, m):
            a[row][j] /= div
        for i in range(n):
            if i != row:
                factor = a[i][col]
                for j in range(col, m):
                    a[i][j] -= factor * a[row][j]
        row += 1
        if row == n:
            break
    for i in range(n):
        if all(abs(a[i][j]) < 1e-12 for j in range(m - 1)) \
           and abs(a[i][m - 1]) > 1e-12:
            return None
    x = [0] * (m - 1)
    for i in range(n):
        pivot_col = None
        for j in range(m - 1):
            if abs(a[i][j]) > 1e-12:
                pivot_col = j
                break
        if pivot_col is not None:
            x[pivot_col] = a[i][m - 1]
    return x



dpos={}
currpos=0
matrix=[]
matriy=[]
solx=[]
soly=[]
for line in sys.stdin:
  if len(line)<2:
    break
  matrix.append([])
  matriy.append([])
  solx.append(0)
  soly.append(0)
  for i in range(len(matrix[0])):
    matrix[-1].append(0)
    matriy[-1].append(0)
  s=line.split()
  if s[2]=='at':
    x,y=s[3].split(',')
    x=int(x)
    y=int(y)
    if s[0] not in dpos:
       dpos[s[0]]=currpos
       currpos+=1
       for i in range(len(matrix)):
          matrix[i].append(0)
          matriy[i].append(0)
    matrix[-1][dpos[s[0]]]=1
    matriy[-1][dpos[s[0]]]=1
    solx[-1]=x
    soly[-1]=y
  elif s[2]=='between':
    a,b,c=s[0],s[3],s[5]
    if a not in dpos:
      dpos[a]=currpos
      currpos+=1
      for i in range(len(matrix)):
        matrix[i].append(0)
        matriy[i].append(0)
    if b not in dpos:
      dpos[b]=currpos
      currpos+=1
      for i in range(len(matrix)):
        matrix[i].append(0)
        matriy[i].append(0)
    if c not in dpos:
          dpos[c]=currpos
          currpos+=1
          for i in range(len(matrix)):
            matrix[i].append(0)
            matriy[i].append(0)
    matrix[-1][dpos[a]]=2
    matrix[-1][dpos[b]]=-1
    matrix[-1][dpos[c]]=-1
    matriy[-1][dpos[a]]=2
    matriy[-1][dpos[b]]=-1
    matriy[-1][dpos[c]]=-1
  else:
    x,y=s[2].split(',')
    x=int(x)
    y=int(y)
    a,b=s[0],s[4]
    if a not in dpos:
      dpos[a]=currpos
      currpos+=1
      for i in range(len(matrix)):
        matrix[i].append(0)
        matriy[i].append(0)
    if b not in dpos:
      dpos[b]=currpos
      currpos+=1
      for i in range(len(matrix)):
        matrix[i].append(0)
        matriy[i].append(0)
    matrix[-1][dpos[a]]=1
    matrix[-1][dpos[b]]=-1
    matriy[-1][dpos[a]]=1
    matriy[-1][dpos[b]]=-1
    solx[-1]=x
    soly[-1]=y
for i in range(len(matrix)):
   matrix[i].append(solx[i])
   matriy[i].append(soly[i])
v1=gauss_jordan(matrix)
v2=gauss_jordan(matriy)
print(v1[dpos['X']], v2[dpos['X']], sep=',')

#OH MY GOD IT WORKED
#IM SO GLAD IT WORKED
#ITS FINALLY OVER
#thank you for making me use gaussian elimination for the very first time i guess xD
#shoutout to that reddit comment who mentioned it, i cant recall who wrote it but you cannot imagine how grateful i am