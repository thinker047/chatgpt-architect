import bpy
from config import CFG
from helpers import coll,mat,box,wall
def build():
 c=coll("01_ARCHITECTURE"); brick=mat("Brickwork",(0.42,.23,.16)); tile=mat("Clay paver",(.48,.30,.20)); plaster=mat("Lime plaster",(.78,.74,.65))
 # Triangular floor plate and perimeter; dimensions are provisional assumptions.
 verts=[(x,y,-.08) for x,y in CFG["footprint"]]+[(x,y,-.18) for x,y in CFG["footprint"]]
 faces=[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)]
 mesh=bpy.data.meshes.new("Triangular floor plate mesh"); mesh.from_pydata(verts,[],faces); mesh.materials.append(tile)
 floor_obj=bpy.data.objects.new("Triangular floor datum — provisional geometry",mesh); c.objects.link(floor_obj)
 p=CFG["footprint"]
 for i,a in enumerate(p):wall("Perimeter masonry "+str(i+1),a,p[(i+1)%3],CFG["wall_height"],CFG["wall_thickness"],brick,c)
 b=CFG["bathroom"]; x,y=b["center"]; w,h=b["size"]
 box("Bathroom west partition",(x-w/2,y,1.55),(.12,h,3.1),plaster,c)
 box("Bathroom north partition",(x,y+h/2,1.55),(w,.12,3.1),plaster,c)
 cx,cy=CFG["courtyard"]["center"]; cw,ch=CFG["courtyard"]["size"]
 box("Courtyard paving datum",(cx,cy,-.015),(cw,ch,.05),tile,c,0)
 box("Courtyard raised planter",(cx,cy,.18),(cw*.55,ch*.48,.32),brick,c)
 bed=CFG["bedroom"]; bx,by=bed["center"]
 box("Sunken bedroom platform datum",(bx,by,-.16),(bed["size"][0],bed["size"][1],.10),tile,c)
 roof=box("ROOF_MASS_HIDE_FOR_CUTAWAY",(3.067,2.833,3.28),(6.0,6.0,.24),brick,c)
 roof["note"]="Schematic roof block; exact triangular roof shape and rooflight need surveyed geometry."
 return c
