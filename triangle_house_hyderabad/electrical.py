from helpers import coll,mat,box,cyl,route
def build():
 c=coll("05_ELECTRICAL"); conduit=mat("Electrical conduit orange",(.85,.35,.08),.4); device=mat("Electrical device",(.12,.14,.16),.35); diffuser=mat("LED diffuser",(.95,.83,.55),.25)
 box("Main distribution board",(.38,5.4,1.55),(.28,.18,.48),device,c)
 paths=[("EL01 lighting",[(.5,5.4,1.6),(1,5.4,2.8),(4.2,5.4,2.8),(4.2,1.4,2.8)]),("EL02 kitchen sockets",[(.5,5.4,1.5),(.5,1,.35),(3.8,1,.35)]),("EL03 bedroom sockets",[(.5,5.4,1.5),(5.8,5.4,.35),(7.4,4.8,.35)]),("EL04 AC",[(.5,5.4,1.5),(8.1,5.4,2.7),(8.1,2,2.7)])]
 for n,p in paths:route(n,p,.025,conduit,c)
 for x,y in [(2,2),(4.5,2),(6.2,4),(7.5,5.7)]:cyl("LED downlight",(x,y,2.95),.10,.045,diffuser,c)
 for x,y in [(1,.7),(3,.7),(5.7,1.3),(7.4,4.6)]:box("Socket outlet",(x,y,.42),(.12,.045,.12),device,c)
 c["engineering_note"]="Schematic only: no cable sizes, breaker ratings, fault calculation or earthing design."
 return c
