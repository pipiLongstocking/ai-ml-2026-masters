from math import log2
T=[("Sunny","Hot","High","Weak","No"),("Sunny","Hot","High","Strong","No"),
   ("Overcast","Hot","High","Weak","Yes"),("Rain","Mild","High","Weak","Yes"),
   ("Rain","Cool","Normal","Weak","Yes"),("Rain","Cool","Normal","Strong","No"),
   ("Overcast","Cool","Normal","Strong","Yes"),("Sunny","Mild","High","Weak","No"),
   ("Sunny","Cool","Normal","Weak","Yes"),("Rain","Mild","Normal","Weak","Yes"),
   ("Sunny","Mild","Normal","Strong","Yes"),("Overcast","Mild","High","Strong","Yes"),
   ("Overcast","Hot","Normal","Weak","Yes"),("Rain","Mild","High","Strong","No")]
COLS=["Outlook","Temperature","Humidity","Wind"]
def H(*c):
    n=sum(c)
    return -sum((x/n)*log2(x/n) for x in c if x>0) if n else 0.0
def yn(rows):
    y=sum(1 for r in rows if r[4]=="Yes"); return y, len(rows)-y
def ent(rows):
    return H(*yn(rows)) if rows else 0.0
def split(rows,i):
    d={}
    for r in rows: d.setdefault(r[i],[]).append(r)
    return dict(sorted(d.items()))
def gain(rows,i):
    return ent(rows)-sum(len(s)/len(rows)*ent(s) for s in split(rows,i).values())
