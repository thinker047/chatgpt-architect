from config import CFG
from helpers import coll,mat,box,cyl
def build():
 c=coll("04_INTERIORS"); ply=mat("Birch plywood",(.70,.52,.31)); fabric=mat("Textile",(.35,.39,.38)); stone=mat("Countertop",(.38,.39,.37)); ceramic=mat("Ceramic",(.84,.85,.82),.25)
 k=CFG["kitchen"]; x,y=k["origin"]; L=k["length"]; d=k["depth"]
 box("Kitchen base carcass",(x+L/2,y+d/2,.45),(L,d,.90),ply,c)
 box("Kitchen worktop",(x+L/2,y+d/2,.94),(L+.04,d+.06,.08),stone,c)
 for i in range(5):box("Kitchen door front "+str(i+1),(x+.35+i*.68,y-.018,.48),(.62,.035,.72),ply,c)
 box("Kitchen wall cabinet",(x+L/2,y+d/2+.12,2.05),(L*.72,.34,.72),ply,c)
 box("Kitchen sink",(x+.85,y+d/2,1),(.55,.38,.06),ceramic,c)
 box("Induction hob",(x+2.45,y+d/2,1),(.62,.42,.035),stone,c)
 box("Sofa base",(5.45,1.45,.25),(2.2,.82,.35),ply,c); box("Sofa cushion",(5.45,1.45,.52),(2.08,.72,.18),fabric,c)
 box("Sofa back",(5.45,1.82,.78),(2.1,.14,.55),fabric,c)
 b=CFG["bedroom"]; bx,by=b["center"]
 box("Sliding bed platform",(bx,by,.22),(1.95,1.25,.18),ply,c); box("Mattress",(bx,by,.38),(1.85,1.15,.16),fabric,c)
 for xx in [bx-.82,bx+.82]:box("Bed slide rail",(xx,by-.72,.08),(.06,1.5,.08),stone,c)
 box("Fold-down desk",(6.05,2.25,.92),(1.25,.58,.08),ply,c)
 box("Bathroom vanity",(1.0,5.25,.8),(.65,.42,.78),ply,c); box("Wash basin",(1,5.25,1.22),(.58,.38,.08),ceramic,c)
 cyl("WC pan",(1.70,5.25,.22),.25,.38,ceramic,c); box("Shower tray",(1.70,5.72,.04),(.85,.75,.08),ceramic,c)
 box("Dining table",(4.15,1.25,.76),(1.05,.68,.08),ply,c)
 return c
