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

#yeah imma use some kind of toposort again :P
#and yes the code is INSANELY unoptimized, its probably the worst code ive done in a while but i dont wanna think too much about it '^^

#function to connect a component to two adjacent ones
def connect(x,y):
   global board
   if x>0 and board[x-1][y] in '|F7':
      if y>0 and board[x][y-1] in '-LF':
         board[x][y]='J'
      elif x+1<len(board) and board[x+1][y] in '|LJ':
         board[x][y]='|'
      else:board[x][y]='L'
   elif y>0 and board[x][y-1] in '-LF':
      if x+1<len(board) and board[x+1][y] in '|LJ':
         board[x][y]='7'
      else:
         board[x][y]='-'
   else:
      board[x][y]='F'
   return

#function to decide the only component that fits in the given tile
def disconnect(x,y):
   global board
   if x==0 or board[x-1][y] in '#-JL':
      if y==0 or board[x][y-1] in '#|J7':
         board[x][y]='F'
      elif x+1==len(board) or board[x+1][y] in '#-F7':
         board[x][y]='-'
      else:
         board[x][y]='7'
   elif y==0 or board[x][y-1] in '#|J7':
       if x+1==len(board) or board[x+1][y] in '#-F7':
          board[x][y]='L'
       else:
          board[x][y]='|'
   else:
      board[x][y]='J'
   return

#lets put the print times first
components='|-F7LJ#'
costs=[2,3,5,7,11,13]
bcost={}
for i in range(6):
   bcost[components[i]]=costs[i]

#also how components affect neighbor the tiles, if it connects we'll put 1, else 0
up=[1,0,0,0,1,1,0]
right=[0,1,1,0,1,0,0]
down=[1,0,1,1,0,0,0]
left=[0,1,0,1,0,1,0]

#input reading
board=[]
for line in sys.stdin:
    if len(line)<2:
       break
    line=line.strip()
    vline=[c for c in line]
    board.append(vline)

#we will say that a tile can be filled if there are either:
#2 prohibitions (obstruction, map border, disconnected component)
#2 conections (components that flow towards that tile, for example -.-, we got 2 - characters going into .)
vp=[[2 for _ in range(len(board[0]))] for _ in range(len(board))]
vc=[[2 for _ in range(len(board[0]))] for _ in range(len(board))]

#lets also take into account the borders of the field
for i in range(len(board)):
   vp[i][0]-=1
   vp[i][-1]-=1
for i in range(len(board[0])):
   vp[0][i]-=1
   vp[-1][i]-=1

#and add the corners if there are not, why not
if board[0][0]=='.':board[0][0]='F'
if board[0][-1]=='.':board[0][-1]='7'
if board[-1][0]=='.':board[-1][0]='L'
if board[-1][-1]=='.':board[-1][-1]='J'

#usual toposort business with the dq and such
dq=deque()
for i in range(len(board)):
   for j in range(len(board[0])):
      if board[i][j] in components:
        dq.append((board[i][j],i,j))

while dq:
   c,x,y=dq.popleft()
   ci=components.find(c)
   if x>0 and board[x-1][y]=='.':
      vp[x-1][y]+=up[ci]-1
      if vp[x-1][y]==0:
         disconnect(x-1,y)
         dq.append((board[x-1][y], x-1, y))
      vc[x-1][y]-=up[ci]
      if vc[x-1][y]==0:
         connect(x-1,y)
         dq.append((board[x-1][y], x-1, y))
   if y>0 and board[x][y-1]=='.':
      vp[x][y-1]+=left[ci]-1
      if vp[x][y-1]==0:
         disconnect(x,y-1)
         dq.append((board[x][y-1], x, y-1))
      vc[x][y-1]-=left[ci]
      if vc[x][y-1]==0:
         connect(x,y-1)
         dq.append((board[x][y-1], x, y-1))
   if x+1<len(board) and board[x+1][y]=='.':
      vp[x+1][y]+=down[ci]-1
      if vp[x+1][y]==0:
         disconnect(x+1,y)
         dq.append((board[x+1][y], x+1,y))
      vc[x+1][y]-=down[ci]
      if vc[x+1][y]==0:
         connect(x+1,y)
         dq.append((board[x+1][y], x+1,y))
   if y+1<len(board[0]) and board[x][y+1]=='.':
      vp[x][y+1]+=right[ci]-1
      if vp[x][y+1]==0:
         disconnect(x,y+1)
         dq.append((board[x][y+1], x, y+1))
      vc[x][y+1]-=right[ci]
      if vc[x][y+1]==0:
         connect(x,y+1)
         dq.append((board[x][y+1], x, y+1))

#with this the matrix needed should be created, now we just need to calculate the construction cost
sol=0
for i in range(len(board)):
   for j in range(len(board[0])):
      c=board[i][j]
      if c in bcost:
         sol+=bcost[c]*(1+i+1000*j)
print(sol)

#couldnt solve part 2, will try again probably on day 13 or something :/