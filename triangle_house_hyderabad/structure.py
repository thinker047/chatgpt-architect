import bpy
from helpers import coll,mat,box
from config import CFG
def build():
 c=coll("02_STRUCTURE"); conc=mat("Concrete",(0.48,.49,.47)); steel=mat("Steel",(.18,.21,.24),.32,.7)
 p=CFG["footprint"]
 import math
 for i,a in enumerate(p):
  b=p[(i+1)%3]; dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy)
  o=box("Strip footing concept "+str(i+1),((a[0]+b[0])/2,(a[1]+b[1])/2,-.48),(L,.58,.48),conc,c)
  o.rotation_euler[2]=math.atan2(dy,dx)
 for x,y in [(0.65,.65),(8,.65),(.65,7.75),(4.2,4)]:
  box("Steel post schematic",(x,y,1.55),(.12,.12,3.1),steel,c)
 box("Primary beam schematic",(4.2,.72,3.12),(7.1,.14,.18),steel,c)
 verts=[(x,y,-.06) for x,y in CFG["footprint"]]+[(x,y,-.24) for x,y in CFG["footprint"]]
 faces=[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)]
 mesh=bpy.data.meshes.new("RCC triangular slab mesh"); mesh.from_pydata(verts,[],faces); mesh.materials.append(conc)
 slab=bpy.data.objects.new("RCC triangular floor slab — schematic",mesh); c.objects.link(slab)
 return c
