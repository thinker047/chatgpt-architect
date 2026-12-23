import bpy, math
from mathutils import Vector
from helpers import coll
from config import CFG
def add_light(name,loc,energy,size,target,collection):
 d=bpy.data.lights.new(name,"AREA"); d.energy=energy; d.shape="DISK"; d.size=size
 o=bpy.data.objects.new(name,d); collection.objects.link(o); o.location=loc
 o.rotation_euler=(Vector(target)-o.location).to_track_quat("-Z","Y").to_euler()
 return o
def build():
 c=coll("09_PRESENTATION"); data=bpy.data.cameras.new("360 Orbit Camera"); cam=bpy.data.objects.new("360 Orbit Camera",data); c.objects.link(cam); bpy.context.scene.camera=cam
 center=Vector((4.1,3.8,1.1)); n=CFG["orbit"]["frames"]; radius=CFG["orbit"]["radius"]; z=CFG["orbit"]["height"]
 for f in [1,n+1]:
  a=2*math.pi*(f-1)/n; cam.location=(center.x+radius*math.cos(a),center.y+radius*math.sin(a),z); cam.rotation_euler=(center-cam.location).to_track_quat("-Z","Y").to_euler()
  cam.keyframe_insert(data_path="location",frame=f); cam.keyframe_insert(data_path="rotation_euler",frame=f)
 data.lens=35; bpy.context.scene.frame_end=n
 add_light("Key softbox",(4,-4,9),1800,8,(4,3,0),c)
 add_light("Courtyard fill",(3,3,6),900,5,(3,3,0),c)
 add_light("Back rim",(9,7,7),1200,6,(4,3,1),c)
 for name,loc,target in [("CAM_ISOMETRIC",(12,-11,11),(4,3,0)),("CAM_TOP",(4.5,4.2,18),(4.5,4.2,0)),("CAM_INTERIOR",(5,-5,4),(4,3,1.2)),("CAM_COURTYARD",(2,1,5),(3,3,0))]:
  d=bpy.data.cameras.new(name); o=bpy.data.objects.new(name,d); c.objects.link(o); o.location=loc; o.rotation_euler=(Vector(target)-o.location).to_track_quat("-Z","Y").to_euler()
 return c
