from helpers import coll,mat,box
def build():
 c=coll("03_ENVELOPE"); glass=mat("Glazing",(0.24,.43,.50),.16); alu=mat("Aluminium",(.16,.18,.20),.3,.65)
 box("Entrance glazing panel",(4.55,.08,1.45),(3.2,.055,2.55),glass,c,0)
 for x in [2.95,4.55,6.15]:box("Glazing mullion",(x,.04,1.45),(.055,.10,2.65),alu,c,.005)
 box("Rooflight glazing",(3.2,3,3.45),(1.65,1.25,.045),glass,c)
 for x in [2.36,4.04]:box("Rooflight frame",(x,3,3.48),(.07,1.35,.08),alu,c)
 return c
