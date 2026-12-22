from math import log2
COLS=["Shape","Colour","Size"]
TR=[("Round","Green","Small","Reject"),("Square","Black","Big","Allow"),
    ("Square","Brown","Big","Allow"),("Round","Brown","Small","Reject"),
    ("Square","Green","Big","Allow"),("Square","Brown","Small","Reject"),
    ("Oval","Green","Big","Reject"),("Oval","Brown","Small","Allow"),
    ("Oval","Green","Small","Reject")]
VA=[("Oval","Black","Small","Reject"),("Round","Brown","Big","Allow"),
    ("Square","Brown","Big","Allow"),("Oval","Green","Small","Allow")]
def H(*c):
    n=sum(c)
    return -sum((x/n)*log2(x/n) for x in c if x>0)+0.0 if n else 0.0
def gini(*c):
    n=sum(c); return 1-sum((x/n)**2 for x in c) if n else 0.0
def yn(rows):
    a=sum(1 for r in rows if r[3]=="Allow"); return a,len(rows)-a
def ent(rows): return H(*yn(rows)) if rows else 0.0
def split(rows,i):
    d={}
    for r in rows: d.setdefault(r[i],[]).append(r)
    return dict(sorted(d.items()))
def gain(rows,i):
    return ent(rows)-sum(len(s)/len(rows)*ent(s) for s in split(rows,i).values())
def splitinfo(rows,i):
    return H(*[len(s) for s in split(rows,i).values()])
def maj(rows):
    a,r=yn(rows); return "Allow" if a>r else "Reject"
# the four prunings of the deck's tree, as prediction functions
def tree(po,ps,pr):
    def p(r):
        if pr: return "Reject"
        if r[0]=="Round": return "Reject"
        if r[0]=="Oval":
            return "Reject" if po else ("Allow" if r[1]=="Brown" else "Reject")
        return "Allow" if ps else ("Allow" if r[2]=="Big" else "Reject")
    return p
def nnodes(po,ps,pr):
    if pr: return 1
    # root + Round leaf + the Oval side + the Square side
    return 1 + 1 + (1 if po else 3) + (1 if ps else 3)
def acc(p,data): return sum(p(r)==r[3] for r in data)/len(data)
# slide 7's temperature row
TEMP=[(40,'No'),(48,'No'),(60,'Yes'),(72,'Yes'),(80,'Yes'),(90,'No')]
def tgain(c):
    lo=[r for r in TEMP if r[0]<c]; hi=[r for r in TEMP if r[0]>=c]
    def h(g): return H(*[sum(1 for r in g if r[1]==k) for k in ('Yes','No')])
    return H(3,3)-len(lo)/6*h(lo)-len(hi)/6*h(hi)

SPL={"Gender":[(6,4),(4,6)],
     "Car Type":[(1,3),(8,0),(1,7)],
     "Customer ID":[(1,0)]*10+[(0,1)]*10}
def gr(v):
    base=H(10,10)
    g=base-sum((a+b)/20*H(a,b) for a,b in v)
    si=H(*[a+b for a,b in v])
    return g,si,g/si
