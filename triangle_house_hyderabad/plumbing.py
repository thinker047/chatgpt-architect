from helpers import coll,mat,route,cyl,box
def build():
 c=coll("06_PLUMBING_DRAINAGE"); cold=mat("Cold water blue",(.08,.35,.85),.25); hot=mat("Hot water red",(.85,.12,.08),.25); waste=mat("Wastewater grey",(.25,.28,.30),.35); rain=mat("Rainwater cyan",(.08,.65,.75),.25)
 cyl("Municipal break tank",(8,7.2,.75),.48,1.3,cold,c); cyl("Borewell storage tank",(8,5.9,.75),.48,1.3,hot,c); box("Pump filter service panel",(7.15,6.55,.55),(.65,.45,.65),waste,c)
 route("Cold water main",[(8,7.2,1.3),(7.4,6.7,1.3),(4.5,6.7,1.3),(2,6.2,1.3),(1,1,1)],.035,cold,c)
 route("Hot water branch",[(7.2,6.5,1.1),(2,6.2,1.1),(1,1,1)],.025,hot,c)
 route("Kitchen waste",[(1.5,.8,.12),(1.5,5.9,.12),(2,6.2,.12)],.04,waste,c)
 route("Bathroom soil waste",[(2,6.2,.12),(.8,7,.12),(.8,8,.12)],.055,waste,c)
 route("Rainwater downpipe",[(3,2.5,3),(.25,2.5,2.8),(.25,7.8,.15)],.045,rain,c)
 c["engineering_note"]="Diagrammatic routes only: pipe sizes, gradients, venting, water quality, air-gap and sewer invert require site design."
 return c
